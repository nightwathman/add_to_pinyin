#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PDF汉字拼音标注工具
功能：读取PDF文件，为汉字添加拼音标注（拼音在汉字上方），并生成新的PDF文件
"""

import os
import sys
import re
from typing import List, Tuple
import PyPDF2
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypinyin import pinyin, Style
import io


class PDFPinyinConverter:
    """PDF拼音转换器"""
    
    def __init__(self, font_path=None):
        """
        初始化转换器
        
        Args:
            font_path: 中文字体路径，如果不提供则使用系统默认字体
        """
        self.font_path = font_path
        self.setup_fonts()
    
    def setup_fonts(self):
        """设置中文字体"""
        try:
            # 尝试注册常见的中文字体
            if self.font_path and os.path.exists(self.font_path):
                pdfmetrics.registerFont(TTFont('ChineseFont', self.font_path))
                self.chinese_font = 'ChineseFont'
            else:
                # 尝试使用系统常见的中文字体
                font_paths = [
                    '/System/Library/Fonts/PingFang.ttc',  # macOS
                    '/System/Library/Fonts/STHeiti Light.ttc',  # macOS
                    '/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf',  # Linux
                    'C:\\Windows\\Fonts\\simsun.ttc',  # Windows
                    'C:\\Windows\\Fonts\\msyh.ttc',  # Windows
                ]
                
                registered = False
                for font_path in font_paths:
                    if os.path.exists(font_path):
                        try:
                            pdfmetrics.registerFont(TTFont('ChineseFont', font_path))
                            self.chinese_font = 'ChineseFont'
                            registered = True
                            print(f"使用字体: {font_path}")
                            break
                        except:
                            continue
                
                if not registered:
                    print("警告: 未找到中文字体，使用默认字体可能无法正确显示中文")
                    self.chinese_font = 'Helvetica'
        except Exception as e:
            print(f"字体设置失败: {e}")
            self.chinese_font = 'Helvetica'
    
    def is_chinese(self, char: str) -> bool:
        """
        判断字符是否为汉字
        
        Args:
            char: 单个字符
            
        Returns:
            是否为汉字
        """
        return '\u4e00' <= char <= '\u9fff'
    
    def get_pinyin(self, text: str) -> List[str]:
        """
        获取文本的拼音
        
        Args:
            text: 输入文本
            
        Returns:
            拼音列表
        """
        return [item[0] for item in pinyin(text, style=Style.NORMAL)]
    
    def extract_text_from_pdf(self, pdf_path: str) -> List[Tuple[str, int]]:
        """
        从PDF中提取文本内容
        
        Args:
            pdf_path: PDF文件路径
            
        Returns:
            包含(文本内容, 页码)的列表
        """
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                pages_content = []
                
                for page_num in range(len(pdf_reader.pages)):
                    page = pdf_reader.pages[page_num]
                    text = page.extract_text()
                    pages_content.append((text, page_num + 1))
                
                return pages_content
        except Exception as e:
            print(f"提取PDF文本失败: {e}")
            return []
    
    def create_text_with_pinyin(self, text: str) -> List[Tuple[str, str, bool]]:
        """
        创建带拼音的文本结构
        
        Args:
            text: 原始文本
            
        Returns:
            (字符, 拼音, 是否汉字)的列表
        """
        result = []
        pinyin_list = self.get_pinyin(text)
        
        for i, char in enumerate(text):
            if self.is_chinese(char):
                py = pinyin_list[i] if i < len(pinyin_list) else ''
                result.append((char, py, True))
            else:
                result.append((char, '', False))
        
        return result
    
    def draw_text_with_pinyin(self, c: canvas.Canvas, text_data: List[Tuple[str, str, bool]], 
                             x: float, y: float, font_size: int = 12, 
                             pinyin_font_size: int = 8):
        """
        在画布上绘制带拼音的文本
        
        Args:
            c: reportlab画布对象
            text_data: 文本数据 [(字符, 拼音, 是否汉字)]
            x: 起始x坐标
            y: 起始y坐标
            font_size: 汉字字体大小
            pinyin_font_size: 拼音字体大小
        """
        current_x = x
        line_height = font_size * 1.5
        
        for char, py, is_chinese in text_data:
            if char == '\n':
                y -= line_height
                current_x = x
                continue
            
            # 检查是否需要换行
            if current_x > 500:  # A4宽度约为595点，留边距
                y -= line_height
                current_x = x
            
            if is_chinese and py:
                # 绘制拼音
                c.setFont('Helvetica', pinyin_font_size)
                pinyin_width = c.stringWidth(py, 'Helvetica', pinyin_font_size)
                char_width = c.stringWidth(char, self.chinese_font, font_size)
                
                # 拼音居中对齐到汉字上方
                pinyin_x = current_x + (char_width - pinyin_width) / 2
                c.drawString(pinyin_x, y + font_size * 0.6, py)
                
                # 绘制汉字
                c.setFont(self.chinese_font, font_size)
                c.drawString(current_x, y, char)
                
                current_x += char_width + 2
            else:
                # 绘制非汉字字符
                c.setFont(self.chinese_font if is_chinese else 'Helvetica', font_size)
                char_width = c.stringWidth(char, self.chinese_font if is_chinese else 'Helvetica', font_size)
                c.drawString(current_x, y, char)
                current_x += char_width
    
    def convert_pdf(self, input_pdf: str, output_pdf: str, font_size: int = 12, 
                   pinyin_font_size: int = 8):
        """
        转换PDF文件，添加拼音标注
        
        Args:
            input_pdf: 输入PDF文件路径
            output_pdf: 输出PDF文件路径
            font_size: 汉字字体大小
            pinyin_font_size: 拼音字体大小
        """
        print(f"开始处理PDF文件: {input_pdf}")
        
        # 提取文本
        pages_content = self.extract_text_from_pdf(input_pdf)
        
        if not pages_content:
            print("未能提取到文本内容")
            return
        
        print(f"共提取 {len(pages_content)} 页内容")
        
        # 创建新的PDF
        c = canvas.Canvas(output_pdf, pagesize=A4)
        width, height = A4
        
        for text, page_num in pages_content:
            print(f"处理第 {page_num} 页...")
            
            # 创建带拼音的文本数据
            text_data = self.create_text_with_pinyin(text)
            
            # 绘制内容
            self.draw_text_with_pinyin(
                c, text_data, 
                x=50, 
                y=height - 50,
                font_size=font_size,
                pinyin_font_size=pinyin_font_size
            )
            
            # 添加页码
            c.setFont('Helvetica', 10)
            c.drawString(width / 2 - 10, 30, str(page_num))
            
            c.showPage()
        
        c.save()
        print(f"完成！输出文件: {output_pdf}")


def main():
    """主函数"""
    print("=" * 60)
    print("PDF汉字拼音标注工具")
    print("=" * 60)
    
    # 获取输入文件
    if len(sys.argv) > 1:
        input_pdf = sys.argv[1]
    else:
        input_pdf = input("请输入PDF文件路径: ").strip()
    
    # 检查文件是否存在
    if not os.path.exists(input_pdf):
        print(f"错误: 文件不存在 - {input_pdf}")
        return
    
    # 生成输出文件名
    if len(sys.argv) > 2:
        output_pdf = sys.argv[2]
    else:
        base_name = os.path.splitext(input_pdf)[0]
        output_pdf = f"{base_name}_with_pinyin.pdf"
    
    # 字体路径（可选）
    font_path = None
    if len(sys.argv) > 3:
        font_path = sys.argv[3]
    
    # 创建转换器并执行转换
    try:
        converter = PDFPinyinConverter(font_path=font_path)
        converter.convert_pdf(input_pdf, output_pdf)
        print("\n处理完成！")
        print(f"输出文件: {output_pdf}")
    except Exception as e:
        print(f"\n处理失败: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

