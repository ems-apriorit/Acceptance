$credsPath = python -c "from config import SENSITIVE_DATA_PATH; print(SENSITIVE_DATA_PATH)"
$creds = Get-Content -Path "$credsPath"
$port = "587"
$server = $creds[9]
$database = $creds[10]
$username = $creds[11]
$password = $creds[12]
$rules1 = "update [Rule] set active = 1 where ruleid = 114776"

# Connection string
$connectionString = "Server=$server;Database=$database;User Id=$username;Password=$password;Encrypt=True;"

Write-Host "`nRule activation`n"
Invoke-Sqlcmd -ServerInstance $server -Database $database -Username $username -Password $password -Query $rules1 -ConnectionTimeout 30
Write-Host "Replication wait timer 15 sec`n"
Start-Sleep -Seconds 15
Write-Host "URL rewrite activated`n"
Send-MailMessage -SmtpServer "$($creds[14])" -Port $port -From "$($creds[22])" -To "$($creds[16])" -Subject "[Acceptance][Inbound]Linkscan - URL Rewrite test" -BodyAsHtml "https://google.com"
Write-Host "Linkscan - URL Rewrite test Message sent"