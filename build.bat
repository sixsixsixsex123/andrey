@echo off
rem Сборка EGE-Generator.exe на Windows (нужен установленный Python 3.10+)
python -m pip install -r requirements.txt pyinstaller
pyinstaller --noconfirm --onefile --windowed --name EGE-Generator main.py
echo.
echo Готово: dist\EGE-Generator.exe
pause
