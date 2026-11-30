import pdfplumber

pdf_path = 'e:/Web sinh lý/17dbcb6c-fe8c-497c-a4b2-562e4ecd4b67_TRẮC NGHIỆM SINH LÝ 2025.pdf'
with pdfplumber.open(pdf_path) as pdf:
    print('PDF1 pages:', len(pdf.pages))
    # Try first 3 pages
    for i in range(min(3, len(pdf.pages))):
        page = pdf.pages[i]
        text = page.extract_text()
        print(f'Page {i+1}: text length = {len(text) if text else 0}')
        if text:
            print(text[:200])