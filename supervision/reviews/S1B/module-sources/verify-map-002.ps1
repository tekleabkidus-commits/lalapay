$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.IO.Compression.FileSystem
$projectRoot = 'C:/Users/Kidus/Documents/ChatGPT/Lapay'
$reviewDir = $PSScriptRoot
$archivePath = Join-Path $projectRoot 'outputs/LalaPay-Implementation-Playbook-1.0.1.zip'
$expectedArchiveHash = 'add956e82cc421303f2935c24368a5e70273e98d4a776b78e30a776823f6ed5b'
$inputPath = Join-Path $projectRoot 'supervision/reviews/S1B/f001/mapped-source-review.json'
$isolatedRoot = Join-Path $projectRoot 'supervision/reviews/S1B/f001/isolated/LalaPay-Implementation-Playbook-1.0.1'
$archiveBefore = (Get-FileHash -Algorithm SHA256 -LiteralPath $archivePath).Hash.ToLowerInvariant()
if ($archiveBefore -ne $expectedArchiveHash) { throw 'Archive identity changed.' }
$rows = @(Get-Content -Raw -LiteralPath $inputPath | ConvertFrom-Json | Where-Object { $_.doc_id -notlike 'spec/*' })
if ($rows.Count -ne 115) { throw 'Expected exactly 115 non-spec mapped rows.' }
$zip = [System.IO.Compression.ZipFile]::OpenRead($archivePath)
$top = 'LalaPay-Implementation-Playbook-1.0.1/'
function Read-ArchiveText([string] $relative) {
    $entry = $zip.GetEntry($top + $relative)
    if ($null -eq $entry) { throw ('Missing archive entry: ' + $relative) }
    $reader = [System.IO.StreamReader]::new($entry.Open(), [System.Text.Encoding]::UTF8, $true)
    try { return $reader.ReadToEnd() } finally { $reader.Dispose() }
}
function Get-ArchiveHash([string] $relative) {
    $stream = $zip.GetEntry($top + $relative).Open()
    $algorithm = [System.Security.Cryptography.SHA256]::Create()
    try { return [System.BitConverter]::ToString($algorithm.ComputeHash($stream)).Replace('-','').ToLowerInvariant() }
    finally { $algorithm.Dispose(); $stream.Dispose() }
}
try {
    $catalog = Read-ArchiveText 'registers/CATALOG.json' | ConvertFrom-Json
    $sourceRows = Read-ArchiveText 'registers/SOURCE-SECTIONS.csv' | ConvertFrom-Csv
    $sectionById = @{}
    foreach ($section in $sourceRows) { $sectionById[$section.section_id] = $section }
    $taskById = @{}
    foreach ($stage in $catalog.stages) { foreach ($task in $stage.substages) { $taskById[$task.id] = $task } }
    $sourceLines = @{}
    $sourceChecks = foreach ($doc in ($rows | Group-Object doc_id)) {
        $sourcePath = 'reference/baseline-2.1.0/' + $doc.Group[0].source_path
        $sourceLines[$doc.Name] = [regex]::Split((Read-ArchiveText $sourcePath), '\r\n|\n|\r')
        $hash = Get-ArchiveHash $sourcePath
        [pscustomobject]@{
            doc_id = $doc.Name
            mapped_rows = $doc.Count
            archive_member = $sourcePath
            sha256 = $hash
            isolated_copy_matches = ((Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $isolatedRoot $sourcePath)).Hash.ToLowerInvariant() -eq $hash)
        }
    }
    $rowChecks = foreach ($row in $rows) {
        $section = $sectionById[$row.section_id]
        $excerpt = $sourceLines[$row.doc_id][([int]$row.start_line - 1)..([int]$row.end_line - 1)] -join "`n"
        $taskTitleMatches = $true
        foreach ($id in ($row.candidate_work_packages -split ';')) {
            if ($taskById[$id].title -cne $row.tasks.$id) { $taskTitleMatches = $false }
        }
        [pscustomobject]@{
            section_id = $row.section_id
            doc_id = $row.doc_id
            start_line = [int]$row.start_line
            end_line = [int]$row.end_line
            title = $row.title
            candidate_work_packages = $row.candidate_work_packages
            excerpt_matches_archive = ($excerpt -ceq $row.source_excerpt)
            queue_matches_archive = ($section.candidate_work_packages -ceq $row.candidate_work_packages)
            task_titles_match_catalog = $taskTitleMatches
        }
    }
    $readTaskIds = @('E7.10','E16.03','U7.01','U7.02','U7.03','U4.04','U1.03','E1.03','E6.04','E6.07','E8.02','E8.04','E8.05','E8.06','E8.07','E8.08','E14.02','E14.03','E14.04','E14.05','U8.07','U13.06','U14.06')
    $scopeTasks = @($readTaskIds | Sort-Object -Unique | ForEach-Object { $taskById[$_] })
    $scopeTasks | ConvertTo-Json -Depth 15 | Set-Content -LiteralPath (Join-Path $reviewDir 'S1B-MAP-002-TASK-SCOPES.json') -Encoding utf8
    $rowChecks | Export-Csv -NoTypeInformation -Encoding utf8 -LiteralPath (Join-Path $reviewDir 'S1B-MAP-002-ROWS.csv')
    $catalogHash = Get-ArchiveHash 'registers/CATALOG.json'
    $catalogMatch = ((Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $isolatedRoot 'registers/CATALOG.json')).Hash.ToLowerInvariant() -eq $catalogHash)
    $sourceRegisterHash = Get-ArchiveHash 'registers/SOURCE-SECTIONS.csv'
} finally { $zip.Dispose() }
$archiveAfter = (Get-FileHash -Algorithm SHA256 -LiteralPath $archivePath).Hash.ToLowerInvariant()
$pass = ($archiveBefore -eq $archiveAfter) -and $catalogMatch -and (@($sourceChecks | Where-Object { -not $_.isolated_copy_matches }).Count -eq 0) -and (@($rowChecks | Where-Object { -not $_.excerpt_matches_archive -or -not $_.queue_matches_archive -or -not $_.task_titles_match_catalog }).Count -eq 0)
$result = [pscustomobject]@{
    verification_id = 'S1B-MAP-002-CHECK-1'
    executed_at_utc = (Get-Date).ToUniversalTime().ToString('o')
    scope = 'Immutable source excerpt, queue and task-title provenance checks; semantic conclusions are the manual review report.'
    pass = $pass
    archive_sha256 = $archiveBefore
    archive_unchanged_after_read = ($archiveBefore -eq $archiveAfter)
    input_json_sha256 = (Get-FileHash -Algorithm SHA256 -LiteralPath $inputPath).Hash.ToLowerInvariant()
    catalog_sha256 = $catalogHash
    isolated_catalog_matches_archive = $catalogMatch
    source_sections_csv_sha256 = $sourceRegisterHash
    source_doc_count = $sourceChecks.Count
    source_row_count = $rowChecks.Count
    checked_task_scope_count = $scopeTasks.Count
    source_checks = $sourceChecks
    failed_rows = @($rowChecks | Where-Object { -not $_.excerpt_matches_archive -or -not $_.queue_matches_archive -or -not $_.task_titles_match_catalog })
}
$result | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $reviewDir 'S1B-MAP-002-CHECK-1.json') -Encoding utf8
$result | ConvertTo-Json -Depth 8
if (-not $pass) { exit 1 }
