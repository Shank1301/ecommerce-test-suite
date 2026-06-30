@echo off
echo ========================================
echo  E-Commerce Automation Setup (Windows)
echo ========================================
echo.

echo [1/4] Creating virtual environment...
python -m venv .venv
call .venv\Scripts\activate

echo [2/4] Installing Python dependencies...
pip install -r requirements.txt

echo [3/4] Installing Playwright browsers...
playwright install --with-deps

echo [4/4] Verifying setup...
pytest --collect-only -q

echo.
echo ========================================
echo  Setup complete! Run tests with:
echo    pytest
echo    pytest --headed   (see the browser)
echo    allure serve allure-results  (reports)
echo ========================================
pause
