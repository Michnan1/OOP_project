@echo off
echo ========================================
echo   drvr. - Setup and Run
echo ========================================
echo.
echo Installing required dependencies...
echo.

pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo.
    echo ERROR: Failed to install dependencies. Please check your internet connection.
    pause
    exit /b 1
)

echo.
echo ========================================
echo   Dependencies installed successfully!
echo ========================================
echo.
echo Starting the application...
echo.

python uche_project.py

pause
