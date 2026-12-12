name: Build Windows 7 Compatible EXE

on:
  push:
    branches: [ main, master ]
  workflow_dispatch:

jobs:
  build-win7:
    runs-on: windows-latest

    steps:
    - name: جلب ملفات الكود من المستودع
      uses: actions/checkout@v4

    - name: تثبيت Python 3.8 (32-bit) لدعم ويندوز 7
      uses: actions/setup-python@v5
      with:
        python-version: '3.8.10'
        architecture: 'x86'

    - name: تثبيت المكتبات المتوافقة
      run: |
        python -m pip install --upgrade pip
        pip install openpyxl==3.0.10 pyinstaller==5.13.2

    - name: تحويل الكود إلى ملف تنفيذي EXE
      run: |
        pyinstaller --onefile --windowed --name "Grades_Calculator_Win7" grades.py

    - name: رفع الملف التنفيذي الجاهز للتحميل
      uses: actions/upload-artifact@v4
      with:
        name: Grades-Calculator-Win7
        path: dist/Grades_Calculator_Win7.exe
