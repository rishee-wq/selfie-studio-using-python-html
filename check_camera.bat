@echo off
REM Check Windows camera permissions and hardware

echo.
echo ===========================================
echo   Camera Diagnostic Tool
echo ===========================================
echo.

echo Checking for webcam hardware...
powershell -Command "Get-PnpDevice -Class Camera | Select-Object Name, Status"

echo.
echo Checking for camera apps permissions...
powershell -Command "Get-ChildItem 'HKCU:\Software\Microsoft\Windows\CurrentVersion\CapabilityAccessManager\ConsentStore\webcam' -ErrorAction SilentlyContinue"

echo.
echo Camera hardware diagnostics:
wmic logicaldisk get name

echo.
echo If camera shows "Unknown" status, check Device Manager:
echo Settings > Devices > Camera
echo.
pause
