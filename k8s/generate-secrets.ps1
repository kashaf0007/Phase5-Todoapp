# Helper script to generate base64 encoded secrets

# Function to encode a string to base64
function Encode-Base64 {
    param([string]$inputString)
    return [System.Convert]::ToBase64String([System.Text.Encoding]::UTF8.GetBytes($inputString))
}

Write-Host "This script will help you generate base64 encoded values for your secrets."

# Get the actual values from user
$databaseUrl = Read-Host -Prompt "Enter your DATABASE_URL (or press Enter to skip)"
$authSecret = Read-Host -Prompt "Enter your BETTER_AUTH_SECRET (or press Enter to skip)"

# Generate base64 encoded values
if ($databaseUrl) {
    $encodedDbUrl = Encode-Base64 -inputString $databaseUrl
    Write-Host ""
    Write-Host "Encoded DATABASE_URL: $encodedDbUrl"
    Write-Host ""
}

if ($authSecret) {
    $encodedAuthSecret = Encode-Base64 -inputString $authSecret
    Write-Host ""
    Write-Host "Encoded AUTH_SECRET: $encodedAuthSecret"
    Write-Host ""
}

Write-Host "Update your secrets.yaml file with these encoded values."
Write-Host "Example secrets.yaml format:"
Write-Host "apiVersion: v1"
Write-Host "kind: Secret"
Write-Host "metadata:"
Write-Host "  name: app-secrets"
Write-Host "type: Opaque"
Write-Host "data:"
Write-Host "  database-url: <encoded-db-url>"
Write-Host "  auth-secret: <encoded-auth-secret>"