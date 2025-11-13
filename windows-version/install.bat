@echo off
echo ========================================
echo Installing Dependencies in Conda Environment
echo ========================================
echo.
echo Activating conda environment 'read'...
call conda activate read
if errorlevel 1 (
    echo Error: Conda environment 'read' not found
    echo Creating new environment...
    call conda create -n read python=3.10 -y
    call conda activate read
)
echo.
echo Installing Python packages...
cd backend
pip install -r requirements.txt
echo.
echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo Environment: read
echo Python version:
python --version
echo.
echo You can now run start.bat to launch the application.
echo.
pause
