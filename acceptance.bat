@echo off
for /f "delims=" %%i in ('python -c "from config import SENSITIVE_DATA_PATH; print(SENSITIVE_DATA_PATH)"') do set "credentialsPath=%%i"
for %%i in ("%credentialsPath%") do cd /d "%%~dpi"


:: Run the test
python acceptance.py
python fileshipping.py

:: Set Path to Notepad++
set NPP_PATH="C:\Program Files\Notepad++\notepad++.exe"

:: Set Files' paths
set FILE1="acceptance result.txt"
set FILE2="acceptance result fileshipper.txt"

:: Open files in Notepad++
%NPP_PATH% %FILE1% %FILE2%
pause