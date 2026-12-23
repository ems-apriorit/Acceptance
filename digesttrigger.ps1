$credsPath = python -c "from config import SENSITIVE_DATA_PATH; print(SENSITIVE_DATA_PATH)"
$creds = Get-Content -Path "$credsPath"
$server = $creds[9]
$database = $creds[10]
$username = $creds[11]
$password = $creds[12]
$mailbox = $creds[30]
$get = "select DigestLastSent from mailbox where mailboxid = $mailbox"

# Connection string
$connectionString = "Server=$server;Database=$database;User Id=$username;Password=$password;Encrypt=True;"

Write-Host "`nGet the data from the table`n"
$result = Invoke-Sqlcmd -ServerInstance $server -Database $database -Username $username -Password $password -Query $get -ConnectionTimeout 30

# Get original date
$originalDate = $result["DigestLastSent"]

# Subtract 2 hours
$newDate = $originalDate.AddHours(-2)

# Format date
$formattedDate = $newDate.ToString("yyyy-MM-dd HH:mm:ss.fff")

Write-Host "`nPut updated data in the table`n"
$change = "update mailbox set DigestLastSent = '$formattedDate' where mailboxid = $mailbox"
Invoke-Sqlcmd -ServerInstance $server -Database $database -Username $username -Password $password -Query $change -ConnectionTimeout 30
Write-Host "`nSpam digest will be sent in next minute`n"