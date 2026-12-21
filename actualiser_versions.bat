@echo off
setlocal
cd /d "%~dp0"

where py >nul 2>nul
if %errorlevel%==0 (
    py -3 scripts\embed_changelog.py
) else (
    python scripts\embed_changelog.py
)

if errorlevel 1 (
    echo.
    echo Echec de l'actualisation des notes de version.
) else (
    echo.
    echo Notes de version actualisees dans index.html.
)
pause
