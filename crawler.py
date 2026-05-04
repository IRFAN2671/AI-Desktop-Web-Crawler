import os
import PyPDF2
import docx

def read_text_file(path):
    with open(path, 'r', encoding='utf-8', errors='ignore') as f:
        return f.read()

def read_pdf(path):
    text = ''
    with open(path, 'rb') as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text += page.extract_text() or ''
    return text

def read_docx(path):
    doc = docx.Document(path)
    return '\n'.join([p.text for p in doc.paragraphs])

def crawl_directory(directory):
    documents = {}
    for root, _, files in os.walk(directory):
        for file in files:
            path = os.path.join(root, file)
            if file.endswith('.txt'):
                text = read_text_file(path)
            elif file.endswith('.pdf'):
                text = read_pdf(path)
            elif file.endswith('.docx'):
                text = read_docx(path)
            else:
                continue
            documents[path] = text
    return documents
