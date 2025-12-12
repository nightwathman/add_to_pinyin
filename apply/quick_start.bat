@echo off
chcp 65001 >nul
REM PDF拼音标注工具 - Windows快速启动脚本

echo ======================================
echo PDF拼音标注工具 - 快速启动
echo ======================================

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误: 未找到Python，请先安装Python
    pause
    exit /b 1
)

echo 找到Python
python --version

echo.
echo 检查依赖包...

REM 检查依赖
python -c "import PyPDF2" >nul 2>&1
if errorlevel 1 (
    set MISSING=1
)

python -c "import pypinyin" >nul 2>&1
if errorlevel 1 (
    set MISSING=1
)

python -c "import reportlab" >nul 2>&1
if errorlevel 1 (
    set MISSING=1
)

if defined MISSING (
    echo 缺少必要的依赖包
    echo.
    set /p INSTALL_CHOICE="是否现在安装? (y/n): "
    
    if /i "%INSTALL_CHOICE%"=="y" (
        echo 安装依赖包...
        pip install -r requirements_pinyin.txt
        
        if errorlevel 1 (
            echo 依赖包安装失败，请手动运行: pip install -r requirements_pinyin.txt
            pause
            exit /b 1
        )
        echo 依赖包安装成功
    ) else (
        echo 请先手动安装依赖: pip install -r requirements_pinyin.txt
        pause
        exit /b 1
    )
) else (
    echo 所有依赖包已安装
)

echo.
echo ======================================
echo 启动PDF拼音标注工具
echo ======================================
echo.

REM 运行程序
if "%~1"=="" (
    python pdf_pinyin_converter.py
) else (
    python pdf_pinyin_converter.py %*
)

pause

