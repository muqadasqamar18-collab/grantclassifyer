@echo off
echo ================================================
echo Grant Document Classifier - Installation
echo ================================================
echo.

echo Checking Python version...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo X Python not found. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

python --version
echo.

echo Installing Python dependencies...
echo.

pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo.
    echo X Installation failed. Please check error messages above.
    pause
    exit /b 1
)

echo.
echo ✓ Installation successful!
echo.
echo ================================================
echo To start the application, run: run.bat
echo Or manually: streamlit run grant_classifier_app.py
echo ================================================
echo.
pause
