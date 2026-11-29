#requires -Version 5.1
# Local, ordinary-user inventory. Output one JSON object on stdout.
[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$WarningPreference = 'SilentlyContinue'
$ProgressPreference = 'SilentlyContinue'

function Measure-LocalField([scriptblock]$Read) {
    try {
        $value = & $Read
        if ($null -eq $value) { return @{ state = 'unavailable' } }
        return @{ state = 'observed'; value = $value }
    } catch {
        # Error text can contain user, endpoint, computer or path identifiers.
        return @{ state = 'unavailable' }
    }
}

function Get-EndpointClass([string]$Endpoint) {
    if ($Endpoint -match '^npipe:////\./pipe/[a-z0-9_-]+$') { return 'local_named_pipe_configured' }
    if ($Endpoint -match '^tcp://(?:127\.0\.0\.1|\[::1\]|localhost)(?::[0-9]+)?/?$') { return 'loopback_tcp_configured' }
    if ($Endpoint -match '^ssh://|^tcp://|^https?://|^npipe:') { return 'remote_or_unverified_transport' }
    return 'unverified_transport'
}

function Test-FixedLocalPath([string]$Path) {
    # Reject UNC, mapped drives, alternate streams, traversal and junctions.
    if ($Path -notmatch '^[a-z]:\\' -or $Path.Substring(2) -match ':|(^|[\\/])\.\.?(?:[\\/]|$)') { return $false }
    $full = [IO.Path]::GetFullPath($Path)
    $root = [IO.Path]::GetPathRoot($full)
    if ([IO.DriveInfo]::new($root).DriveType -ne [IO.DriveType]::Fixed) { return $false }
    $current = $root
    foreach ($part in $full.Substring($root.Length).Split('\', [StringSplitOptions]::RemoveEmptyEntries)) {
        $current = [IO.Path]::Combine($current, $part)
        if ([IO.File]::GetAttributes($current) -band [IO.FileAttributes]::ReparsePoint) { return $false }
    }
    return $true
}

function Get-DockerSelection {
    if (-not $env:DOCKER_CONTEXT -and $env:DOCKER_HOST) {
        return @{ source = 'DOCKER_HOST'; transport = Get-EndpointClass $env:DOCKER_HOST }
    }
    # Never use arbitrary PATH executables or a redirected client configuration.
    if ($env:DOCKER_CONFIG) { return @{ source = 'custom_config'; transport = 'unverified' } }
    $cli = [IO.Path]::Combine($env:ProgramFiles, 'Docker\Docker\resources\bin\docker.exe')
    $config = [IO.Path]::Combine($env:USERPROFILE, '.docker')
    if (-not (Test-FixedLocalPath $cli) -or -not (Test-FixedLocalPath $config)) { throw 'unavailable' }
    $configFile = [IO.Path]::Combine($config, 'config.json')
    if (-not (Test-FixedLocalPath $configFile)) { throw 'unavailable' }
    $name = & $cli context show 2>$null
    if ($LASTEXITCODE -ne 0 -or $name -isnot [string] -or $name -notmatch '^[a-z0-9][a-z0-9_.-]{0,127}$') { throw 'unavailable' }
    if ($name -ne 'default') {
        $sha = [Security.Cryptography.SHA256]::Create()
        try { $hash = [BitConverter]::ToString($sha.ComputeHash([Text.Encoding]::UTF8.GetBytes($name))).Replace('-','').ToLowerInvariant() } finally { $sha.Dispose() }
        $meta = [IO.Path]::Combine($config, "contexts\meta\$hash\meta.json")
        if (-not (Test-FixedLocalPath $meta)) { throw 'unavailable' }
    }
    # Both commands inspect local CLI metadata. Never query a Docker daemon.
    $endpoint = & $cli context inspect --format '{{(index .Endpoints "docker").Host}}' $name 2>$null
    if ($LASTEXITCODE -ne 0 -or $endpoint -isnot [string]) { throw 'unavailable' }
    $source = if ($env:DOCKER_CONTEXT) { 'DOCKER_CONTEXT' } else { 'selected_client_context' }
    return @{ source = $source; transport = Get-EndpointClass $endpoint }
}

function Get-RegistryNumber([string]$Key, [string]$Name) {
    $p = Get-ItemProperty -LiteralPath $Key -Name $Name
    if ($null -ne $p.$Name) { [int]$p.$Name }
}

$report = [ordered]@{
    format = 'lalapay.windows-host-inventory.v1'
    powershell = $PSVersionTable.PSVersion.ToString()
    host_custody = 'unverified'
    guest_and_fixture_controls = 'unverified'
    material_authority = 'not_granted'
    conclusion = 'not_qualified'
}
if ([Environment]::OSVersion.Platform -ne [PlatformID]::Win32NT) {
    $report.collection = 'requires_local_windows'
    $report | ConvertTo-Json
    exit 2
}

$report.collection = 'local_windows_inventory'
$report.os = Measure-LocalField {
    $os = Get-CimInstance -ClassName Win32_OperatingSystem -Property Caption,Version,BuildNumber,OSArchitecture,FreePhysicalMemory,DataExecutionPrevention_Available
    [ordered]@{ product = $os.Caption; version = $os.Version; build = $os.BuildNumber; architecture = $os.OSArchitecture
        free_ram_GiB = if ($null -ne $os.FreePhysicalMemory) { [math]::Round($os.FreePhysicalMemory / 1MB, 1) }
        hardware_DEP_available = $os.DataExecutionPrevention_Available }
}
$report.system = Measure-LocalField {
    $cs = Get-CimInstance -ClassName Win32_ComputerSystem -Property TotalPhysicalMemory,HypervisorPresent,AutomaticManagedPagefile
    [ordered]@{ ram_GiB = if ($null -ne $cs.TotalPhysicalMemory) { [math]::Round($cs.TotalPhysicalMemory / 1GB, 1) }
        hypervisor_present = $cs.HypervisorPresent; automatic_pagefile = $cs.AutomaticManagedPagefile }
}
$report.cpu_packages = Measure-LocalField {
    @(foreach ($p in (Get-CimInstance -ClassName Win32_Processor -Property Architecture,Manufacturer,Name,NumberOfCores,NumberOfLogicalProcessors,VirtualizationFirmwareEnabled,VMMonitorModeExtensions,SecondLevelAddressTranslationExtensions)) {
        [ordered]@{ architecture_code = $p.Architecture; manufacturer = $p.Manufacturer; model = $p.Name
            cores = $p.NumberOfCores; logical = $p.NumberOfLogicalProcessors; virtualization_firmware = $p.VirtualizationFirmwareEnabled
            vm_monitor_extensions = $p.VMMonitorModeExtensions; SLAT = $p.SecondLevelAddressTranslationExtensions }
    })
}
$report.disk = Measure-LocalField {
    $disks = @(Get-CimInstance -ClassName Win32_LogicalDisk -Filter 'DriveType=3' -Property FreeSpace)
    $usable = @($disks | Where-Object { $null -ne $_.FreeSpace })
    [ordered]@{ fixed_volumes = $disks.Count; measured = $usable.Count
        largest_free_GiB = if ($usable.Count) { [math]::Floor(($usable | Measure-Object FreeSpace -Maximum).Maximum / 1GB) }
        total_free_GiB = if ($usable.Count) { [math]::Floor(($usable | Measure-Object FreeSpace -Sum).Sum / 1GB) } }
}
$report.features = [ordered]@{}
foreach ($feature in 'Microsoft-Hyper-V-All','Microsoft-Hyper-V-Hypervisor','VirtualMachinePlatform','Microsoft-Windows-Subsystem-Linux','HypervisorPlatform') {
    $report.features[$feature] = Measure-LocalField {
        $f = Get-CimInstance -ClassName Win32_OptionalFeature -Filter "Name='$feature'" -Property InstallState
        if ($null -ne $f.InstallState) { switch ([int]$f.InstallState) { 1 {'enabled'} 2 {'disabled'} 3 {'absent'} default {'unknown'} } }
    }
}
$report.services = [ordered]@{}
foreach ($service in 'vmms','vmcompute','WslService','LxssManager','com.docker.service') {
    $report.services[$service] = Measure-LocalField { (Get-Service -Name $service).Status.ToString() }
}
$report.wsl_registered_current_user = Measure-LocalField {
    $key = 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Lxss'
    $counts = [ordered]@{ v1 = 0; v2 = 0; unspecified = 0 }
    foreach ($entry in (Get-ChildItem -LiteralPath $key)) {
        switch ($entry.GetValue('Version')) { 1 { $counts.v1++ } 2 { $counts.v2++ } default { $counts.unspecified++ } }
    }
    $counts
}
$report.wsl_package_version_current_user = Measure-LocalField {
    (Get-AppxPackage -Name MicrosoftCorporationII.WindowsSubsystemForLinux).Version.ToString()
}
$report.docker_desktop_version = Measure-LocalField {
    $path = [IO.Path]::Combine($env:ProgramFiles, 'Docker\Docker\Docker Desktop.exe')
    if (Test-FixedLocalPath $path) { [Diagnostics.FileVersionInfo]::GetVersionInfo($path).ProductVersion }
}
$report.docker_cli_version = Measure-LocalField {
    $path = [IO.Path]::Combine($env:ProgramFiles, 'Docker\Docker\resources\bin\docker.exe')
    if (Test-FixedLocalPath $path) { [Diagnostics.FileVersionInfo]::GetVersionInfo($path).ProductVersion }
}
$report.docker_context = Measure-LocalField { Get-DockerSelection }
$report.active_pagefile_count = Measure-LocalField { @(Get-CimInstance -ClassName Win32_PageFileUsage -Property AllocatedBaseSize).Count }
$report.hibernate_registry = Measure-LocalField { Get-RegistryNumber 'HKLM:\SYSTEM\CurrentControlSet\Control\Power' 'HibernateEnabled' }
$report.fast_startup_registry = Measure-LocalField { Get-RegistryNumber 'HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager\Power' 'HiberbootEnabled' }
$report.crash_dump_registry = Measure-LocalField { Get-RegistryNumber 'HKLM:\SYSTEM\CurrentControlSet\Control\CrashControl' 'CrashDumpEnabled' }
$report | ConvertTo-Json -Depth 8
