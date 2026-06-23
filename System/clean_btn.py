import os
import glob
import re

html_files = glob.glob('c:/Users/ASUS/Documents/Django/Student Management System/System/Templates/**/*.html', recursive=True)

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    new_content = re.sub(r'<button type="button" class="btn-close" data-bs-dismiss="alert"></button>', '', content)
    new_content = re.sub(r'<button type="button" class="close" data-dismiss="alert" aria-label="Close">\s*<span aria-hidden="true">&times;</span>\s*</button>', '', new_content)
    
    if new_content != content:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f'Updated {file}')
