import os
import re
import docx
from pypdf import PdfReader
from fpdf import FPDF
import markdown

def extract_text_from_file(file_path):
    ext = os.path.splitext(file_path)[1].lower().replace(".", "")
    
    if ext == "docx":
        doc = docx.Document(file_path)
        paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
        return "\n\n".join(paragraphs)
        
    elif ext == "pdf":
        reader = PdfReader(file_path)
        pages_text = []
        for page in reader.pages:
            text = page.extract_text()
            if text:
                pages_text.append(text)
        return "\n\n".join(pages_text)
        
    elif ext in ["txt", "md", "html", "htm", "csv", "log"]:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
        if ext in ["html", "htm"]:
            content = re.sub(r"<[^>]+>", "", content)
        return content
        
    else:
        raise ValueError(f"Формат .{ext} не поддерживается для чтения текста.")

def save_as_pdf(text, output_path):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    
    # Ищем системный шрифт с поддержкой кириллицы
    font_candidates = [
        r"C:\Windows\Fonts\arial.ttf",
        r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\calibri.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/System/Library/Fonts/Supplemental/Arial.ttf"
    ]
    
    font_loaded = False
    for font_path in font_candidates:
        if os.path.exists(font_path):
            pdf.add_font("CustomFont", "", font_path)
            pdf.set_font("CustomFont", size=12)
            font_loaded = True
            break
            
    if not font_loaded:
        pdf.set_font("Helvetica", size=12)
        text = text.encode("latin-1", "replace").decode("latin-1")

    for line in text.split("\n"):
        pdf.multi_cell(0, 7, text=line)
        
    pdf.output(output_path)

def convert_document(input_path, output_path, target_format):
    text = extract_text_from_file(input_path)
    if not text.strip():
        text = "(Пустой документ / Empty document)"

    if target_format == "txt":
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(text)

    elif target_format == "md":
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(text)

    elif target_format == "docx":
        doc = docx.Document()
        for para in text.split("\n\n"):
            doc.add_paragraph(para)
        doc.save(output_path)

    elif target_format == "html":
        html_body = markdown.markdown(text)
        full_html = f"""<!DOCTYPE html>
<html lang="ru">
<head><meta charset="UTF-8"><title>ASIMM Document</title>
<style>body {{ font-family: Arial, sans-serif; max-width: 800px; margin: 40px auto; line-height: 1.6; }}</style>
</head>
<body>{html_body}</body>
</html>"""
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(full_html)

    elif target_format == "pdf":
        save_as_pdf(text, output_path)
