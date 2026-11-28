$ErrorActionPreference = 'Stop'
$reviewDir = $PSScriptRoot
$manifest = Get-Content -Raw -LiteralPath (Join-Path $reviewDir 'S1B-SRC-002-SNAPSHOT-1.json') | ConvertFrom-Json
$fileResults = foreach ($entry in $manifest.files) {
    $paths = @(
        (Join-Path $manifest.snapshot_root $entry.path),
        (Join-Path $manifest.frozen_baseline_root $entry.path),
        (Join-Path $manifest.original_docs_root $entry.path)
    )
    $hashes = @($paths | ForEach-Object { (Get-FileHash -Algorithm SHA256 -LiteralPath $_).Hash.ToLowerInvariant() })
    [pscustomobject]@{ path = $entry.path; matches = (@($hashes | Where-Object { $_ -ne $entry.sha256 }).Count -eq 0) }
}
$inventoryPath = Join-Path $manifest.snapshot_root 'backend/01-BACKEND-ARCHITECTURE.md'
$modules = @(Get-Content -LiteralPath $inventoryPath | Select-String '^\| \*\*([A-Za-z]+)\*\*' | ForEach-Object { $_.Matches[0].Groups[1].Value })
$result = [pscustomobject]@{
    verification_id = 'S1B-SRC-002-CHECK-1'
    executed_at_utc = (Get-Date).ToUniversalTime().ToString('o')
    scope = 'Source byte equality and inventory extraction only; not application or behavioral testing.'
    file_count = $fileResults.Count
    all_hashes_match = (@($fileResults | Where-Object { -not $_.matches }).Count -eq 0)
    backend01_matrix_module_count = $modules.Count
    backend01_matrix_has_SupportLookup = ($modules -contains 'SupportLookup')
    backend01_matrix_modules = $modules
    files = $fileResults
}
$result | ConvertTo-Json -Depth 6
if (-not $result.all_hashes_match) { exit 1 }
