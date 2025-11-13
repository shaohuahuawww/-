@echo off
echo ========================================
echo PDF Reader with Translation App
echo ========================================
echo.
echo Activating conda environment 'read'...
call conda activate read
if errorlevel 1 (
    echo Error: Failed to activate conda environment
    echo Please make sure conda is installed and initialized
    pause
    exit /b 1
)
echo Environment activated successfully!
echo.
echo Starting Flask server...
cd backend
python app.py
pause
