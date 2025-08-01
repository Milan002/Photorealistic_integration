#!/usr/bin/env python3

import pdfplumber
import sys

def extract_text_from_pdf(pdf_path):
    """Extract text from PDF using pdfplumber"""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            text = ""
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
            return text
    except Exception as e:
        print(f"Error extracting text: {e}")
        return None

if __name__ == "__main__":
    pdf_path = "Assignment _ AI Engineer.pdf"
    text = extract_text_from_pdf(pdf_path)
    if text:
        print(text)
    else:
        print("Failed to extract text from PDF")
