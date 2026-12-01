"""Build a local, unsigned, no-dev PHP runtime archive from a committed revision."""
import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tarfile
from tempfile import TemporaryDirectory
from zipfile import ZipFile


RUNTIME_PATHS = ("app", "artisan", "bootstrap", "composer.json", "composer.lock", "config",
                 "database/migrations", "public", "routes", "storage")


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def stage_distributions(packages, cache, provenance, expected_hash, stage):
    if digest(provenance) != expected_hash:
        raise ValueError("Distribution provenance seal mismatch")
    approved = {(row["package"], row["version"], row["reference"]): row
                for row in json.loads(provenance.read_bytes()) if row["exit"] == 0}
    for package in packages:
        name = package["name"]
        dist = package["dist"]
        if not re.fullmatch(r"[a-z0-9_.-]+/[a-z0-9_.-]+", name) or ".." in name:
            raise ValueError("Invalid Composer package name")
        row = approved[(name, package["version"], dist["reference"])]
        filename = hashlib.sha1(dist["url"].encode()).hexdigest() + ".zip"
        relative = Path("files") / name / filename
        source = cache / relative
        if source.resolve(strict=True) != source or not source.is_file():
            raise ValueError("Expected a regular unlinked distribution file")
        target = stage / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
        if digest(target) != row["sha256"]:
            raise ValueError(f"Distribution checksum mismatch for {name}")
        with ZipFile(target) as archive:
            if archive.comment != dist["reference"].encode():
                raise ValueError(f"Distribution Git identity mismatch for {name}")


def build(repo, revision, image, cache, provenance, provenance_hash, output):
    if not re.fullmatch(r"[0-9a-f]{40}", revision) or not re.fullmatch(r"sha256:[0-9a-f]{64}", image):
        raise ValueError("An exact Git revision and immutable local PHP image ID are required")
    if not (cache / "files").is_dir():
        raise ValueError("Expected a verified Composer distribution cache")
    output.mkdir(parents=True, exist_ok=False)
    commands = []

    def capture(argv, name, binary=False):
        path = output / name
        with path.open("xb") as stream:
            result = subprocess.run(argv, stdout=stream, stderr=subprocess.PIPE)
        err = output / (name + ".stderr")
        err.write_bytes(result.stderr)
        commands.append({"argv": argv, "exit": result.returncode, "output_sha256": digest(path),
                         "stderr_sha256": digest(err)})
        (output / "commands.json").write_text(json.dumps(commands, indent=2) + "\n")
        if result.returncode:
            raise RuntimeError(f"{name} exited {result.returncode}")
        return path if binary else path.read_text().strip()

    tree = capture(["git", "-C", str(repo), "rev-parse", revision + ":application"], "application-tree")
    source = capture(["git", "-C", str(repo), "archive", "--format=tar", tree, "--", *RUNTIME_PATHS],
                     "runtime-source.tar", binary=True)
    with TemporaryDirectory(dir=output) as temp, TemporaryDirectory(dir=output) as private_cache:
        app = Path(temp)
        with tarfile.open(source) as archive:
            if any(not (m.isdir() or m.isfile()) for m in archive):
                raise ValueError("Unexpected non-regular runtime source entry")
            archive.extractall(app, filter="data")
        # Regenerate Laravel discovery for the installed production packages on first boot.
        for item in (app / "bootstrap/cache").iterdir():
            if item.name != ".gitkeep":
                if not item.is_file():
                    raise ValueError("Unexpected cache directory in the selected source")
                item.unlink()
        lock = json.loads((app / "composer.lock").read_bytes())
        lock_hash = digest(app / "composer.lock")
        stage_distributions(lock["packages"], cache, provenance, provenance_hash, Path(private_cache))
        home = output / "composer-home"
        home.mkdir()
        (home / "config.json").write_text('{"config":{"cache-read-only":true}}\n')
        base = ["docker", "run", "--rm", "--pull=never", "--network", "none", "--read-only", "--cap-drop=ALL",
                "--security-opt=no-new-privileges", "--user", f"{os.getuid()}:{os.getgid()}",
                "--tmpfs", "/tmp:rw,nosuid,nodev,mode=1777", "--workdir", "/app", "--mount",
                f"type=bind,src={app},dst=/app", "--mount",
                f"type=bind,src={private_cache},dst=/cache,readonly", "--mount",
                f"type=bind,src={home},dst=/tool-home,readonly", "-e", "COMPOSER_HOME=/tool-home",
                "-e", "COMPOSER_CACHE_DIR=/cache", "-e", "COMPOSER_DISABLE_NETWORK=1", image]
        composer = ["composer", "--no-plugins", "--no-scripts", "--no-interaction"]
        capture([*base, "php", "-v"], "php-version")
        capture([*base, *composer, "--version"], "composer-version")
        capture([*base, *composer, "install", "--no-dev", "--prefer-dist", "--optimize-autoloader",
                 "--no-progress"], "install")
        capture([*base, *composer, "check-platform-reqs", "--no-dev"], "platform")
        installed = json.loads((app / "vendor/composer/installed.json").read_bytes())
        def identify(rows):
            return sorted((p["name"], p["version"], p["dist"]["reference"]) for p in rows)
        if (digest(app / "composer.lock") != lock_hash or installed["dev"]
                or identify(installed["packages"]) != identify(lock["packages"])):
            raise ValueError("Installed runtime packages differ from the production lock")

        target = output / "backend-runtime.tar.gz"
        with target.open("xb") as raw, gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as zipped:
            with tarfile.open(fileobj=zipped, mode="w", dereference=True) as archive:
                for path in sorted(app.rglob("*")):
                    if path.is_symlink() or not (path.is_dir() or path.is_file()):
                        raise ValueError("Unexpected non-regular runtime artifact entry")
                    member = archive.gettarinfo(str(path), arcname=path.relative_to(app).as_posix())
                    member.uid = member.gid = member.mtime = 0
                    member.uname = member.gname = ""
                    member.mode = 0o755 if path.is_dir() or member.mode & 0o111 else 0o644
                    if member.isdir():
                        archive.addfile(member)
                    else:
                        with path.open("rb") as stream:
                            archive.addfile(member, stream)
        report = {"revision": revision, "application_tree": tree, "image": image,
                  "composer_lock_sha256": lock_hash, "distribution_provenance_sha256": provenance_hash,
                  "production_packages": len(installed["packages"]),
                  "artifact_sha256": digest(target), "artifact": target.name, "provenance": "LOCAL_UNSIGNED"}
        (output / "artifact.json").write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--revision", required=True)
    parser.add_argument("--image", required=True)
    parser.add_argument("--composer-cache", type=Path, required=True)
    parser.add_argument("--dist-provenance", type=Path, required=True)
    parser.add_argument("--dist-provenance-sha256", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    build(args.repo.resolve(), args.revision, args.image, args.composer_cache.resolve(),
          args.dist_provenance.resolve(), args.dist_provenance_sha256, args.output.resolve())
