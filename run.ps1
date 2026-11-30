param([int]$Port = 8000)

$php = Get-Command php -ErrorAction SilentlyContinue
if (-not $php) {
    throw 'PHP is required. Install PHP 8 with PDO MySQL, then run this script again.'
}
if (-not $env:DB_USER -or -not $env:DB_PASSWORD) {
    throw 'Set DB_USER and DB_PASSWORD in this PowerShell session first. See .env.example.'
}

Push-Location $PSScriptRoot
try {
    Write-Host "Hospital application: http://localhost:$Port"
    & $php.Source -S "localhost:$Port"
} finally {
    Pop-Location
}
