import PyPDF2

pdf_path = 'e:/Web sinh lý/1000 cau trac nghiem sinh ly hoc.pdf'
reader = PyPDF2.PdfReader(pdf_path)
print('PDF2 pages:', len(reader.pages))

all_text = []
for i, page in enumerate(reader.pages):
    try:
        text = page.extract_text()
        if text:
            all_text.append('=== PAGE ' + str(i+1) + ' ===')
            all_text.append(text)
    except Exception as e:
        print('Error on page ' + str(i+1) + ': ' + str(e))

output_path = 'e:/Web sinh lý/pdf2_text.txt'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(all_text))

print('Extracted ' + str(len(all_text)) + ' text blocks to ' + output_path)
print('Total chars: ' + str(sum(len(t) for t in all_text)))