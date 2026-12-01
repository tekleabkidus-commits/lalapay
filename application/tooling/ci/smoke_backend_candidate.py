"""Exercise the exact expanded PHP archive with no network, application key, or database."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tarfile
from tempfile import TemporaryDirectory


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def smoke(artifact, expected_hash, image, output):
    if sha256(artifact) != expected_hash or not re.fullmatch(r"sha256:[0-9a-f]{64}", image):
        raise ValueError("Expected a sealed archive and immutable local PHP image ID")
    output.mkdir(parents=True, exist_ok=False)
    harness = Path(__file__).with_suffix(".php").resolve()
    with TemporaryDirectory(dir=output) as extracted:
        with tarfile.open(artifact, "r:gz") as archive:
            if any(not (member.isfile() or member.isdir()) for member in archive):
                raise ValueError("Unexpected archive entry")
            archive.extractall(extracted, filter="data")
        uid, gid = os.getuid(), os.getgid()
        scratch = f"rw,nosuid,nodev,noexec,mode=0700,uid={uid},gid={gid},size=16m"
        command = ["docker", "run", "--rm", "--pull=never", "--network=none", "--read-only",
                   "--cap-drop=ALL", "--security-opt=no-new-privileges", "--user", f"{uid}:{gid}",
                   "--workdir", "/app", "--tmpfs", "/tmp:" + scratch,
                   "--tmpfs", "/app/bootstrap/cache:" + scratch, "--tmpfs", "/app/storage:" + scratch,
                   "--mount", f"type=bind,src={extracted},dst=/app,readonly",
                   "--mount", f"type=bind,src={harness},dst=/probe.php,readonly",
                   image, "php", "/probe.php"]
        result = subprocess.run(command, capture_output=True)
        (output / "stdout").write_bytes(result.stdout)
        (output / "stderr").write_bytes(result.stderr)
        report = {"artifact_sha256": expected_hash, "harness_sha256": sha256(harness), "argv": command,
                  "exit": result.returncode, "stdout_sha256": sha256(output / "stdout"),
                  "stderr_sha256": sha256(output / "stderr")}
        (output / "smoke.json").write_text(json.dumps(report, indent=2) + "\n")
        return result.returncode


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--sha256", required=True)
    parser.add_argument("--image", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    raise SystemExit(smoke(args.archive, args.sha256, args.image, args.output.resolve()))
