# Starts the portal without storing database credentials in the repository.
$password = Read-Host "MySQL root password" -AsSecureString
$bstr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($password)
try {
    $env:MYSQL_PASSWORD = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($bstr)
    & "$PSScriptRoot\.venv\Scripts\python.exe" "$PSScriptRoot\app.py"
}
finally {
    if ($bstr -ne [IntPtr]::Zero) { [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($bstr) }
    Remove-Item Env:MYSQL_PASSWORD -ErrorAction SilentlyContinue
}
