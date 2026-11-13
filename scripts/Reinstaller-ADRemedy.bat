@echo off
chcp 65001 >nul
title Reinstallation ADRemedy
echo ============================================
echo   Reinstallation dADRemedy (version corrigee)
echo ============================================
echo.
echo Fermeture dADRemedy sil est ouvert...
taskkill /IM ADRemedy.exe /F >nul 2>&1
cd /d "%~dp0.."
echo.
echo Etape 1/2 : construction de lapplication (quelques minutes)...
powershell -NoProfile -ExecutionPolicy Bypass -File ".\packaging\Construire-Application.ps1" -Oui
if errorlevel 1 goto erreur
echo.
echo Etape 2/2 : installation...
for %%f in (dist\ADRemedy-*-installation.exe) do set INSTALLATEUR=%%f
if defined INSTALLATEUR (
  start "" /wait "%INSTALLATEUR%"
) else (
  powershell -NoProfile -ExecutionPolicy Bypass -File ".\scripts\Creer-Raccourcis.ps1"
)
echo.
echo Termine : ouvrez ADRemedy depuis le Bureau ou le menu Demarrer.
pause
exit /b 0
:erreur
echo.
echo [ERREUR] La construction a echoue : faites une capture de cette fenetre et envoyez-la a Claude.
pause
exit /b 1
