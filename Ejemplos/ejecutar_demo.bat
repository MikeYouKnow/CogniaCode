@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist "00_demostracion_final.exe" (
    python "..\main.py" "00_demostracion_final.cog" --build-exe "00_demostracion_final.exe"
    if errorlevel 1 (
        echo No se pudo generar la demostracion. Comprueba Python y GCC MinGW de 32 bits.
        pause
        exit /b 1
    )
)
"00_demostracion_final.exe"
pause
