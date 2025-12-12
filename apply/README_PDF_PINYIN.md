# PDF汉字拼音标注工具

这是一个Python程序，可以为PDF文件中的汉字自动添加拼音标注，拼音显示在汉字上方。

## 功能特点

- ✅ 自动识别PDF中的汉字
- ✅ 为每个汉字添加拼音标注（拼音位于汉字上方）
- ✅ 保持原有文本格式
- ✅ 支持自定义字体
- ✅ 跨平台支持（Windows、macOS、Linux）

## 安装依赖

在使用前，请先安装所需的Python库：

```bash
pip install -r requirements_pinyin.txt
```

或者手动安装：

```bash
pip install PyPDF2 pypinyin reportlab
```

## 使用方法

### 方法1：命令行交互模式

直接运行程序，按提示输入文件路径：

```bash
python pdf_pinyin_converter.py
```

### 方法2：命令行参数模式

```bash
python pdf_pinyin_converter.py 输入文件.pdf [输出文件.pdf] [字体路径]
```

**示例：**

```bash
# 基本使用（自动生成输出文件名）
python pdf_pinyin_converter.py example.pdf

# 指定输出文件名
python pdf_pinyin_converter.py example.pdf output_with_pinyin.pdf

# 指定自定义字体
python pdf_pinyin_converter.py example.pdf output.pdf /path/to/font.ttf
```

### 方法3：作为模块导入

```python
from pdf_pinyin_converter import PDFPinyinConverter

# 创建转换器
converter = PDFPinyinConverter()

# 转换PDF
converter.convert_pdf(
    input_pdf="input.pdf",
    output_pdf="output_with_pinyin.pdf",
    font_size=12,
    pinyin_font_size=8
)
```

## 参数说明

- `input_pdf`: 输入的PDF文件路径（必需）
- `output_pdf`: 输出的PDF文件路径（可选，默认为原文件名加`_with_pinyin`后缀）
- `font_path`: 自定义中文字体路径（可选）
- `font_size`: 汉字字体大小（默认12）
- `pinyin_font_size`: 拼音字体大小（默认8）

## 支持的字体

程序会自动尝试使用系统中的中文字体：

**macOS:**
- PingFang.ttc
- STHeiti Light.ttc

**Linux:**
- DroidSansFallbackFull.ttf

**Windows:**
- simsun.ttc (宋体)
- msyh.ttc (微软雅黑)

如果需要使用特定字体，可以通过`font_path`参数指定。

## 注意事项

1. **PDF格式限制**：程序能够处理大多数标准PDF文件，但对于扫描版PDF（图片格式）效果有限
2. **字体支持**：确保系统中安装了中文字体，否则可能无法正确显示
3. **性能**：处理大型PDF文件时可能需要较长时间
4. **版权**：请确保你有权处理和分发相关PDF文件

## 示例输出

**原始文本：**
```
中国是一个伟大的国家
```

**输出效果：**
```
zhōng guó shì  yī  gè wěi dà  de guó jiā
  中    国  是 一 个 伟  大 的 国  家
```

## 故障排除

### 问题1：无法提取PDF文本
**解决方案**：确保PDF不是扫描版（图片格式），如果是扫描版，需要先进行OCR识别。

### 问题2：中文显示为方框或乱码
**解决方案**：
- 确保系统安装了中文字体
- 尝试指定自定义字体路径

### 问题3：ImportError: No module named 'xxx'
**解决方案**：
```bash
pip install PyPDF2 pypinyin reportlab
```

## 技术栈

- **PyPDF2**: PDF文件读取
- **pypinyin**: 汉字拼音转换
- **reportlab**: PDF文件生成

## 许可证

本项目仅供学习和研究使用。

## 更新日志

### v1.0.0 (2025-12-12)
- 初始版本
- 支持基本的PDF汉字拼音标注功能
- 跨平台字体支持
- 命令行和模块化使用方式

