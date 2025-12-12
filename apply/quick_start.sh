#!/bin/bash
# PDF拼音标注工具 - 快速启动脚本

echo "======================================"
echo "PDF拼音标注工具 - 快速启动"
echo "======================================"

# 检查Python是否安装
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到Python3，请先安装Python3"
    exit 1
fi

echo "✓ 找到Python3: $(python3 --version)"

# 检查依赖是否安装
echo ""
echo "检查依赖包..."

missing_packages=()

if ! python3 -c "import PyPDF2" 2>/dev/null; then
    missing_packages+=("PyPDF2")
fi

if ! python3 -c "import pypinyin" 2>/dev/null; then
    missing_packages+=("pypinyin")
fi

if ! python3 -c "import reportlab" 2>/dev/null; then
    missing_packages+=("reportlab")
fi

if [ ${#missing_packages[@]} -ne 0 ]; then
    echo "缺少以下依赖包: ${missing_packages[*]}"
    echo ""
    read -p "是否现在安装? (y/n): " install_choice
    
    if [ "$install_choice" = "y" ] || [ "$install_choice" = "Y" ]; then
        echo "安装依赖包..."
        pip3 install -r requirements_pinyin.txt
        
        if [ $? -eq 0 ]; then
            echo "✓ 依赖包安装成功"
        else
            echo "✗ 依赖包安装失败，请手动运行: pip3 install -r requirements_pinyin.txt"
            exit 1
        fi
    else
        echo "请先手动安装依赖: pip3 install -r requirements_pinyin.txt"
        exit 1
    fi
else
    echo "✓ 所有依赖包已安装"
fi

# 运行程序
echo ""
echo "======================================"
echo "启动PDF拼音标注工具"
echo "======================================"
echo ""

# 如果提供了命令行参数，直接使用
if [ $# -gt 0 ]; then
    python3 pdf_pinyin_converter.py "$@"
else
    # 否则进入交互模式
    python3 pdf_pinyin_converter.py
fi

