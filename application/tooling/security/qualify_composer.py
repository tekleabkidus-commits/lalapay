"""One-off E0.06 advisory reproduction for the identified historical and repaired locks."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import sys

from scan_gates import PIN, dependency_negative_control, run_command, save
from scan_policy import aggregate, composer_result

PHP_IMAGE = "php:8.3.30-cli@sha256:92ff31bbd049fd199bf3700719374e4594b2baa7324eefc459bda26d622c3ea9"
COMPOSER_SHA256 = "c86ce603fe836bf0861a38c93ac566c8f1e69ac44b2445d9b7a6a17ea2e9972a"
MANIFEST_SHA256 = "032660bc24b51272879e4d2fdd9a0424bdff2d575a73c343e3e5e5f1a5c4a182"
LOCKS = {
    "candidate": ("7fec94d095312e2bcca137dd80f7e1bcd66804da", "f3a2331bd26a7a343902140c424cc54187397a9c544321e02a2722692b0e5785"),
    "historical": ("4f81d01162603e74ca0539a8b640160d91cc809d", "e7896e6c09a7a0122b74a9625615e96c73b07ee0498edc0d33400480fe13d834"),
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def blob(commit, name):
    return subprocess.check_output(["git", "show", f"{commit}:application/{name}"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("phar", type=Path)
    parser.add_argument("node_dir", type=Path)
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(mode=0o700, parents=True, exist_ok=False)
    phar_bytes = args.phar.read_bytes()
    if sha(phar_bytes) != COMPOSER_SHA256:
        raise ValueError("Unverified Composer executable")
    phar = out / "composer.phar"
    phar.write_bytes(phar_bytes)
    phar.chmod(0o444)
    docker = ["docker", "run", "--rm", "--read-only", "--cap-drop=ALL",
              "--security-opt=no-new-privileges", "--user=65534:65534",
              "--tmpfs", "/tmp:nosuid,nodev,size=128m", "-e", "COMPOSER_HOME=/tmp/composer-home",
              "--mount", f"type=bind,source={phar},target=/tool/composer.phar,readonly"]
    node = str(args.node_dir.resolve() / "bin/node")
    npm = [node, str(args.node_dir.resolve() / "lib/node_modules/npm/bin/npm-cli.js")]
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    if os.environ.get("GITHUB_SHA", head) != head:
        raise ValueError("Unexpected checkout")
    result = {"checkout": head, "status": "INCOMPLETE", "php_image": PHP_IMAGE,
              "composer_sha256": COMPOSER_SHA256, "python": sys.version, "platform": platform.platform(),
              "run_id": os.environ.get("GITHUB_RUN_ID"), "attempt": os.environ.get("GITHUB_RUN_ATTEMPT"),
              "acceptance": "NOT_GRANTED", "versions": {}, "audits": {}}
    save(out / "report.json", result)
    for name, argv, expected in [
        ("php", [*docker, PHP_IMAGE, "php", "-r", "echo PHP_VERSION;"], PIN["php_version"]),
        ("composer", [*docker, PHP_IMAGE, "php", "/tool/composer.phar", "--version", "--no-ansi"], "Composer version " + PIN["composer_version"] + " "),
        ("node", [node, "--version"], PIN["node_version"]),
        ("npm", [*npm, "--version"], PIN["npm_version"]),
    ]:
        code, raw, record = run_command(argv, out, out, "version-" + name)
        value = raw.decode().strip()
        matches = value.startswith(expected) if name == "composer" else value == expected
        if code != 0 or not matches:
            raise RuntimeError(f"{name} version check failed")
        result["versions"][name] = {"value": value, "command": record}
    for name, (commit, lock_sha) in LOCKS.items():
        scope = out / name
        scope.mkdir()
        scope.chmod(0o755)
        for file, expected in [("composer.json", MANIFEST_SHA256), ("composer.lock", lock_sha)]:
            data = blob(commit, file)
            if sha(data) != expected or (name == "candidate" and blob(head, file) != data):
                raise ValueError("Unexpected work-package input")
            path = scope / file
            path.write_bytes(data)
            path.chmod(0o444)
        argv = [*docker, "--mount", f"type=bind,source={scope},target=/project,readonly",
                "-w", "/project", PHP_IMAGE, "php", "/tool/composer.phar", "--no-plugins",
                "--no-scripts", "--no-interaction", "--no-cache", "audit", "--locked",
                "--format=json", "--abandoned=fail"]
        code, raw, record = run_command(argv, out, out, "audit-" + name)
        try:
            actual = composer_result(json.loads(raw), code)
        except (ValueError, KeyError, TypeError):
            actual = {"status": "FAIL", "reason": "Missing or inconsistent full Composer JSON response"}
        result["audits"][name] = {"commit": commit, "lock_sha256": lock_sha,
                                  "manifest_sha256": MANIFEST_SHA256, "command": record, "result": actual}
        save(out / "report.json", result)
    for file in ("npm-userconfig", "npm-globalconfig"):
        (out / file).touch()
    npm += ["--userconfig", str(out / "npm-userconfig"), "--globalconfig", str(out / "npm-globalconfig"),
            "--registry=https://registry.npmjs.org", "--cache", str(out / "npm-cache"), "--ignore-scripts=true"]
    seeded = dependency_negative_control(npm, out)
    result["seeded_dependency_control"] = seeded
    historical = result["audits"]["historical"]["result"]
    detected = historical["status"] == "FAIL" and any(
        f["package"] == "laravel/framework" and f["advisory_id"] == "PKSA-yxbx-3c9s-cjt9"
        for f in historical.get("findings", [])
    )
    result["historical_enforcement"] = detected and aggregate([{"status": "COMMAND_PASSED"}, historical]) == "FAIL"
    passed = (result["audits"]["candidate"]["result"]["status"] == "COMMAND_PASSED"
              and result["historical_enforcement"] and seeded["status"] == "COMMAND_PASSED")
    result["status"] = "SCOPED_COMMANDS_PASSED" if passed else "FAIL"
    save(out / "report.json", result)
    print(result["status"])
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
