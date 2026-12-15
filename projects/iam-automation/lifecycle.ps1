# Read-only joiner/mover/leaver action planner. No AD or Graph calls.
param([string]$InputPath = (Join-Path $PSScriptRoot 'sample.json'))
$ErrorActionPreference = 'Stop'
$data = Get-Content -LiteralPath $InputPath -Raw | ConvertFrom-Json
$roles = @{ Support = @('helpdesk'); Finance = @('finance-read'); IT = @('it-support') }
$accounts = @{}
foreach ($a in $data.directory) {
    if ([string]::IsNullOrWhiteSpace($a.id) -or $accounts.ContainsKey($a.id)) {
        throw "Missing or duplicate directory ID: $($a.id)"
    }
    $accounts[$a.id] = $a
}
$seen = @{}
$plan = foreach ($h in $data.hr) {
    if ([string]::IsNullOrWhiteSpace($h.id) -or $seen.ContainsKey($h.id)) {
        throw "Missing or duplicate HR ID: $($h.id)"
    }
    $seen[$h.id] = $true
    $a = $accounts[$h.id]
    if ($h.status -eq 'terminated') {
        if ($a -and $a.enabled) {
            [pscustomobject]@{ Id=$h.id; Action='ReviewDisable'; DesiredGroups=@(); ApprovalRequired=$true }
        }
        continue
    }
    if ($h.status -ne 'active' -or -not $roles.ContainsKey($h.department)) {
        throw "Unknown status or department: $($h.id)"
    }
    $desired = $roles[$h.department]
    $action = $null
    if (-not $a) { $action = 'ReviewProvision' }
    elseif (-not $a.enabled) { $action = 'ReviewReactivate' }
    elseif ($a.department -ne $h.department -or
        ((@($a.groups | Sort-Object -Unique) -join ',') -ne (@($desired | Sort-Object -Unique) -join ','))) {
        $action = 'ReviewGroupAlignment'
    }
    if ($action) {
        [pscustomobject]@{ Id=$h.id; Action=$action; DesiredGroups=$desired; ApprovalRequired=$true }
    }
}
@($plan) | ConvertTo-Json -Depth 4
