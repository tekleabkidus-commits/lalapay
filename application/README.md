# LalaPay application foundation

Source authority is the sibling documentation/ release 2.1.0, verified through tooling/baseline/. Current reconciled progress is ../delivery/engineering/E00/EXECUTION.md. Preserved kit handoffs and the supervisor-controlled planning pointer are linked there; folder presence does not imply domain implementation.

Install with `composer install --no-scripts --no-plugins`. Run `composer test`, `composer architecture`, `composer standards` and `composer analyse`. No automatic key generation, database migration, asset publishing or postinstall scripts are configured. The clean upstream Laravel skeleton was used only for artisan/public boot files; no rejected demo input is used.

All 36 canonical modules have explicit empty layers. Business HTTP surfaces and unconfigured internal access are denied. No tenant, payment, ledger, provider, scheduler, UI or queue publisher is implemented by this scaffold. Hosting capability verification and named human code owners remain pending.

## First developer smoke in WSL2 Ubuntu

Run these Bash commands in the existing LalaPay repository on Windows with its local Linux Docker engine. The November 2026 smoke target is the reviewed integration candidate below. This is a synthetic source-checkout smoke. The private release archive has a separate hash and packaged smoke receipt. The PC operator should keep the logs locally and share only a redacted summary. An empty or failed log does not establish a passing test.

### Prepare a disposable source copy

Use a directory on the WSL Linux filesystem with sufficient free space, including space for Docker Desktop's separate image store if prerequisites are missing. The shell below keeps the checkout and existing services intact. It requires Bash, Git, tar, sha256sum and access to the already running local Docker engine. Verify the repository's origin points to the intended LalaPay repository before fetching.

```bash
set -euo pipefail
umask 077
revision=9e8c5a69bf6a272eaa46c9c939f5b738de49d7e5
run=$(mktemp -d "${TMPDIR:-/tmp}/lalapay-smoke.XXXXXXXX")
mkdir "$run/source" "$run/evidence" "$run/tools" "$run/npm-home"
seal() {
    (cd "$run/evidence" && find . -maxdepth 1 -type f ! -name SHA256SUMS -print0 |
        sort -z | xargs -0 -r sha256sum > SHA256SUMS)
}
trap 'rc=$?; seal || rc=1; exit "$rc"' EXIT
printf '%s\n' "$revision" > "$run/evidence/revision"
record() {
    local label=$1 rc=0
    shift
    printf '%q ' "$@" > "$run/evidence/$label.command"
    printf '\n' >> "$run/evidence/$label.command"
    date -u +%FT%TZ > "$run/evidence/$label.start"
    local meter=()
    if [[ -x /usr/bin/time ]]; then meter=(/usr/bin/time -v); fi
    { time -p "${meter[@]}" "$@"; } > "$run/evidence/$label.log" 2>&1 || rc=$?
    printf '%s\n' "$rc" > "$run/evidence/$label.exit"
    cat "$run/evidence/$label.log"
    return "$rc"
}
record fetch git fetch --no-tags origin refs/heads/verification/foundation-candidate-20261129
record verify-head bash -c 'test "$(git rev-parse "FETCH_HEAD^{commit}")" = "$1"' _ "$revision"
record snapshot bash -o pipefail -c '
    git archive "$1" application frontend implementation-playbook-1.0.0/reference/baseline-2.1.0/docs-engineering/api/09-ERROR-CATALOG.md |
    tar -xf - -C "$2"
' _ "$revision" "$run/source"
cd "$run/source"
record wsl-kernel uname -srmo
record disk-start df -Pk .
record memory-start free -m
# Confirm this socket belongs to your current local Docker Desktop integration.
test -S /var/run/docker.sock
local_docker=(env -u DOCKER_CONTEXT -u DOCKER_HOST -u DOCKER_TLS_VERIFY -u DOCKER_CERT_PATH docker --host=unix:///var/run/docker.sock)
record docker "${local_docker[@]}" version --format '{{.Client.Version}} {{.Server.Version}} {{.Server.Os}}/{{.Server.Arch}}'
```

Record the Windows-side result of `wsl.exe --version` and the Ubuntu row from `wsl.exe --list --verbose`. Verify version 2 and the local Docker Desktop Linux/amd64 engine. The Docker CLI can also select remote hosts. Confirm the active endpoint is the intended local daemon before mounting the source copy. Proceed one process at a time.

### Start Laravel and exercise its HTTP entry point

Use an existing project PHP container with PHP 8.3.30, Composer 2.9.5 and the extensions in composer.json. If that tag is absent, follow the optional tool installation below before running this block. Use the same Bash session for each block so its variables and receipt function remain available. The dependency step needs the locked distributions. The command below downloads them from the usual Composer package hosts. For an offline installation, supply a writable disposable copy of a trusted Composer cache and set COMPOSER_CACHE_DIR to that mounted copy. The application test container has no external network, published ports, service credentials or database. It starts and ends its own loopback-only HTTP server.

```bash
image=$("${local_docker[@]}" image inspect --format '{{.Id}}' lalapay-e0-php:8.3.30)
record image "${local_docker[@]}" image inspect --format '{{.Id}} {{.Os}}/{{.Architecture}}' "$image"
box=("${local_docker[@]}" run --rm --pull=never --cpus=1 --memory=512m --memory-swap=512m
     --pids-limit=128 --read-only --cap-drop=ALL --security-opt=no-new-privileges
     --user "$(id -u):$(id -g)" --workdir /app --env APP_ENV=ci
     --env HOME=/tmp --env COMPOSER_HOME=/tmp/composer
     --tmpfs /tmp:rw,nosuid,nodev,size=96m
     --mount "type=bind,src=$run/source/application,dst=/app")
record deps "${box[@]}" "$image" sh -ec '
    php -v
    composer --version
    composer --no-plugins --no-scripts validate --strict
    composer --no-plugins --no-scripts --no-interaction install --prefer-dist --no-progress
    composer --no-plugins --no-scripts check-platform-reqs
'
record backend "${box[@]}" --network=none "$image" sh -ec '
    trap '\''for f in memory.max memory.peak cpu.max; do
        if [ -r "/sys/fs/cgroup/$f" ]; then printf "%s " "$f"; cat "/sys/fs/cgroup/$f"; fi
    done'\'' EXIT
    php artisan --version
    php artisan config:show app.name --no-ansi >/dev/null
    echo "Configuration key app.name loaded"
    php vendor/bin/phpunit tests/Feature/FoundationBootTest.php
    php tooling/ci/smoke_backend_candidate.php
'
```

Expected results include `Laravel Framework 13.44.1`, a successful `app.name` configuration lookup, and three passing PHPUnit cases. The HTTP harness verifies the complete problem response including the correlation ID. The unauthenticated `/internal/health` response is 403. Both `/absent` and `/__test/health` return 404. A host-level or shared cgroup counter is not a workload-specific peak. Keep any Docker limit warning and report only resource figures the runtime actually measured.

### Run the frontend units serially

Use the project-tested Node 24.14.1 and npm 11.11.0 pair. The frontend declares Node >=24.14.1. Keep the npm cache and HOME in the disposable directory. The first install can require access to the approved registry. Only the unit test command runs here.

```bash
cd "$run/source/frontend"
record node node --version
record npm npm --version
node_env=(env -i PATH="$PATH" HOME="$run/npm-home" CI=1 NODE_ENV=development
          UV_THREADPOOL_SIZE=1 RAYON_NUM_THREADS=1 npm_config_cache="$run/npm-home/cache")
record frontend-install "${node_env[@]}" npm ci --ignore-scripts --include=dev --include=optional --maxsockets=1
record frontend-unit "${node_env[@]}" NODE_OPTIONS=--max-old-space-size=256 npm test -- --maxWorkers=1 --no-file-parallelism
record disk-end df -Pk .
record memory-end free -m
record footprint du -sk "$run/source" "$run/tools" "$run/npm-home"
seal
printf 'Private smoke evidence: %s/evidence\n' "$run"
```

The shell seals receipts on exit, including the first command failure. If one tool is missing, the local operator can still run each independent lane in a fresh prepared shell. The private receipts record what ran. When available, GNU time records process maximum RSS. Its Docker measurement covers the client. Host snapshots show available memory at the time of collection. Node's heap setting limits the JavaScript heap of each process. Check host memory headroom before installation or test execution.

### Optional project-local tool installation

Use these only for missing tools. Keep the existing Docker service running. The following is for Linux amd64 in the disposable directory created above. It installs no Windows or Ubuntu host packages. The Docker build downloads the pinned PHP base and Debian build packages. Budget space in Docker Desktop's own store first. Debian package versions are resolved at build time. Record the actual resulting image ID.

```bash
mkdir "$run/tools/php-build"
cd "$run/tools/php-build"
record composer-download curl --fail --silent --show-error --location --proto '=https' --proto-redir '=https' --output composer.phar https://getcomposer.org/download/2.9.5/composer.phar
printf '%s  composer.phar\n' c86ce603fe836bf0861a38c93ac566c8f1e69ac44b2445d9b7a6a17ea2e9972a | sha256sum -c -
cat > Dockerfile <<'DOCKERFILE'
FROM php:8.3.30-cli@sha256:92ff31bbd049fd199bf3700719374e4594b2baa7324eefc459bda26d622c3ea9
RUN apt-get update && apt-get install -y --no-install-recommends libpq-dev libicu-dev unzip git ca-certificates && docker-php-ext-install -j1 bcmath intl pdo_pgsql && rm -rf /var/lib/apt/lists/*
COPY composer.phar /usr/local/bin/composer
RUN chmod 0755 /usr/local/bin/composer
DOCKERFILE
record image-build "${local_docker[@]}" build --platform linux/amd64 -t lalapay-e0-php:8.3.30 -f Dockerfile .
```

If the Node/npm pair is missing, unpack the project-tested official distribution in the same disposable directory.

```bash
cd "$run/tools"
record node-download curl --fail --silent --show-error --location --proto '=https' --proto-redir '=https' --output node.tar.xz https://nodejs.org/dist/v24.14.1/node-v24.14.1-linux-x64.tar.xz
printf '%s  node.tar.xz\n' 84d38715d449447117d05c3e71acd78daa49d5b1bfa8aacf610303920c3322be | sha256sum -c -
tar -xJf node.tar.xz
export PATH="$run/tools/node-v24.14.1-linux-x64/bin:$PATH"
```
