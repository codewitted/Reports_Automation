@echo off
echo Installing dependencies...
pip install -r requirements.txt

echo Building Executable...
pyinstaller --noconfirm --onefile --console --name "JiraReportGenerator" --add-data "templates;templates" main.py

echo Build Complete!
echo You can find the executable in the 'dist' folder.
pause
