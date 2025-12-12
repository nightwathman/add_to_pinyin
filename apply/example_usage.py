#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PDF拼音标注工具 - 使用示例
演示如何使用PDFPinyinConverter类
"""

from pdf_pinyin_converter import PDFPinyinConverter
import os


def example_1_basic_usage():
    """示例1：基本使用"""
    print("\n" + "="*60)
    print("示例1：基本使用")
    print("="*60)
    
    input_file = "test_input.pdf"  # 替换为你的PDF文件路径
    output_file = "test_output_with_pinyin.pdf"
    
    if not os.path.exists(input_file):
        print(f"请先准备输入文件: {input_file}")
        return
    
    # 创建转换器
    converter = PDFPinyinConverter()
    
    # 转换PDF
    converter.convert_pdf(input_file, output_file)
    
    print(f"完成！查看输出文件: {output_file}")


def example_2_custom_font_size():
    """示例2：自定义字体大小"""
    print("\n" + "="*60)
    print("示例2：自定义字体大小")
    print("="*60)
    
    input_file = "test_input.pdf"
    output_file = "test_output_large_font.pdf"
    
    if not os.path.exists(input_file):
        print(f"请先准备输入文件: {input_file}")
        return
    
    converter = PDFPinyinConverter()
    
    # 使用更大的字体
    converter.convert_pdf(
        input_file, 
        output_file,
        font_size=16,  # 汉字字体大小
        pinyin_font_size=10  # 拼音字体大小
    )
    
    print(f"完成！查看输出文件: {output_file}")


def example_3_custom_font():
    """示例3：使用自定义字体"""
    print("\n" + "="*60)
    print("示例3：使用自定义字体")
    print("="*60)
    
    input_file = "test_input.pdf"
    output_file = "test_output_custom_font.pdf"
    
    # 指定字体路径（根据你的系统调整）
    font_path = "/System/Library/Fonts/PingFang.ttc"  # macOS示例
    # font_path = "C:\\Windows\\Fonts\\msyh.ttc"  # Windows示例
    # font_path = "/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf"  # Linux示例
    
    if not os.path.exists(input_file):
        print(f"请先准备输入文件: {input_file}")
        return
    
    if not os.path.exists(font_path):
        print(f"字体文件不存在: {font_path}")
        print("将使用默认字体")
        font_path = None
    
    converter = PDFPinyinConverter(font_path=font_path)
    converter.convert_pdf(input_file, output_file)
    
    print(f"完成！查看输出文件: {output_file}")


def example_4_batch_process():
    """示例4：批量处理多个PDF文件"""
    print("\n" + "="*60)
    print("示例4：批量处理")
    print("="*60)
    
    # PDF文件列表
    pdf_files = [
        "file1.pdf",
        "file2.pdf",
        "file3.pdf",
    ]
    
    converter = PDFPinyinConverter()
    
    for input_file in pdf_files:
        if not os.path.exists(input_file):
            print(f"跳过不存在的文件: {input_file}")
            continue
        
        # 生成输出文件名
        base_name = os.path.splitext(input_file)[0]
        output_file = f"{base_name}_with_pinyin.pdf"
        
        print(f"\n处理: {input_file} -> {output_file}")
        
        try:
            converter.convert_pdf(input_file, output_file)
            print(f"✓ 成功处理: {input_file}")
        except Exception as e:
            print(f"✗ 处理失败: {input_file}, 错误: {e}")
    
    print("\n批量处理完成！")


def example_5_directory_process():
    """示例5：处理目录中的所有PDF文件"""
    print("\n" + "="*60)
    print("示例5：处理目录中的所有PDF")
    print("="*60)
    
    source_dir = "pdf_folder"  # 源文件夹
    output_dir = "pdf_folder_with_pinyin"  # 输出文件夹
    
    if not os.path.exists(source_dir):
        print(f"源文件夹不存在: {source_dir}")
        print("请先创建文件夹并放入PDF文件")
        return
    
    # 创建输出目录
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"创建输出目录: {output_dir}")
    
    # 查找所有PDF文件
    pdf_files = [f for f in os.listdir(source_dir) if f.lower().endswith('.pdf')]
    
    if not pdf_files:
        print(f"在 {source_dir} 中没有找到PDF文件")
        return
    
    print(f"找到 {len(pdf_files)} 个PDF文件")
    
    converter = PDFPinyinConverter()
    
    success_count = 0
    fail_count = 0
    
    for pdf_file in pdf_files:
        input_path = os.path.join(source_dir, pdf_file)
        output_path = os.path.join(output_dir, pdf_file)
        
        print(f"\n处理: {pdf_file}")
        
        try:
            converter.convert_pdf(input_path, output_path)
            print(f"✓ 成功")
            success_count += 1
        except Exception as e:
            print(f"✗ 失败: {e}")
            fail_count += 1
    
    print("\n" + "="*60)
    print(f"处理完成！成功: {success_count}, 失败: {fail_count}")
    print(f"输出目录: {output_dir}")
    print("="*60)


def create_test_pdf():
    """创建一个测试用的PDF文件"""
    print("\n" + "="*60)
    print("创建测试PDF文件")
    print("="*60)
    
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    
    output_file = "test_input.pdf"
    
    try:
        # 注册中文字体
        font_paths = [
            '/System/Library/Fonts/PingFang.ttc',
            'C:\\Windows\\Fonts\\simsun.ttc',
            '/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf',
        ]
        
        font_registered = False
        for font_path in font_paths:
            if os.path.exists(font_path):
                try:
                    pdfmetrics.registerFont(TTFont('ChineseFont', font_path))
                    font_registered = True
                    break
                except:
                    continue
        
        c = canvas.Canvas(output_file, pagesize=A4)
        width, height = A4
        
        # 写入测试文本
        if font_registered:
            c.setFont('ChineseFont', 14)
        else:
            c.setFont('Helvetica', 14)
        
        y = height - 100
        test_texts = [
            "欢迎使用PDF拼音标注工具！",
            "这是一个测试文件。",
            "中国是一个伟大的国家。",
            "学习汉语拼音很重要。",
            "今天天气真好！",
        ]
        
        for text in test_texts:
            c.drawString(100, y, text)
            y -= 30
        
        c.save()
        print(f"✓ 测试PDF已创建: {output_file}")
        print("现在可以运行示例程序了！")
        
    except Exception as e:
        print(f"✗ 创建测试PDF失败: {e}")


def main():
    """主函数"""
    print("="*60)
    print("PDF拼音标注工具 - 使用示例")
    print("="*60)
    
    print("\n可用的示例：")
    print("0. 创建测试PDF文件")
    print("1. 基本使用")
    print("2. 自定义字体大小")
    print("3. 使用自定义字体")
    print("4. 批量处理多个文件")
    print("5. 处理目录中的所有PDF")
    
    choice = input("\n请选择要运行的示例 (0-5)，或按Enter退出: ").strip()
    
    examples = {
        '0': create_test_pdf,
        '1': example_1_basic_usage,
        '2': example_2_custom_font_size,
        '3': example_3_custom_font,
        '4': example_4_batch_process,
        '5': example_5_directory_process,
    }
    
    if choice in examples:
        examples[choice]()
    else:
        print("退出")


if __name__ == "__main__":
    main()

