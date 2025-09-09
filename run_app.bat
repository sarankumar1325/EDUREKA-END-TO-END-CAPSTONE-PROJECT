@echo off
echo ========================================
echo   AdventureWorks ML Platform Setup (UV)
echo ========================================
echo.

echo Checking UV installation...
uv --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ UV not found. Installing UV...
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
    echo Please restart this script after UV installation completes.
    pause
    exit /b 1
)

echo ✅ UV is installed
echo.

echo Step 1: Setting up UV environment...
if not exist .venv (
    echo Creating virtual environment...
    uv venv
)

echo Step 2: Installing required packages with UV...
uv pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ❌ UV installation failed, trying with pip...
    pip install -r requirements.txt
)
echo.

echo Step 3: Training ML models...
uv run python build_models.py
echo.

echo Step 4: Starting Streamlit application...
echo Opening http://localhost:8501 in your browser...
echo.
echo Press Ctrl+C to stop the application
echo.
uv run streamlit run app.py

pause
