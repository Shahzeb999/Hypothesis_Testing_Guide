@echo off
echo ========================================
echo  Installing Dependencies
echo ========================================
echo.
echo This will install all required packages...
echo.
python --version
echo.
echo Installing packages from requirements.txt...
pip install -r requirements.txt
echo.
echo ========================================
echo  Installation Complete!
echo ========================================
echo.
echo To run the application, use:
echo   1. Double-click "run_app.bat"
echo   OR
echo   2. Run: streamlit run hypothesis_testing_app.py
echo.
pause

