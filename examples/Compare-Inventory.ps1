# In-memory example. No file access or external dependencies.
function Compare-Inventory {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory)] [hashtable] $Expected,
        [Parameter(Mandatory)] [hashtable] $Observed
    )

    if ($Expected.Count -eq 0) { throw 'Empty reference inventory' }
    $issues = @(
        foreach ($name in $Expected.Keys) {
            if (-not $Observed.ContainsKey($name)) {
                "missing $name"
            } elseif ($Expected[$name] -cne $Observed[$name]) {
                "changed $name"
            }
        }
        foreach ($name in $Observed.Keys) {
            if (-not $Expected.ContainsKey($name)) { "unexpected $name" }
        }
    )
    [pscustomobject]@{
        Matches = ($issues.Count -eq 0)
        Issues  = @($issues | Sort-Object)
    }
}

$reference = @{ catalog = 'v2'; summary = 'v1' }
$candidate = @{ catalog = 'v1'; notes = 'v1' }
Compare-Inventory -Expected $reference -Observed $candidate
