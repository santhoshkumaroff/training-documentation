import markdown
from weasyprint import HTML
import os
import re

# CSS styling for the PDF
CSS_STYLE = """
@page {
    size: A4;
    margin: 2cm;
    @top-center {
        content: "Excel + Power BI Training Manual";
        font-size: 9pt;
        color: #666;
    }
    @bottom-center {
        content: counter(page);
        font-size: 9pt;
        color: #666;
    }
}

body {
    font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 11pt;
    line-height: 1.6;
    color: #333;
    max-width: 100%;
}

h1 {
    color: #2c3e50;
    font-size: 24pt;
    border-bottom: 3px solid #3498db;
    padding-bottom: 10px;
    page-break-before: always;
    margin-top: 30px;
}

h1:first-of-type {
    page-break-before: avoid;
}

h2 {
    color: #2980b9;
    font-size: 18pt;
    border-bottom: 2px solid #bdc3c7;
    padding-bottom: 8px;
    margin-top: 25px;
    page-break-after: avoid;
}

h3 {
    color: #34495e;
    font-size: 14pt;
    margin-top: 20px;
    page-break-after: avoid;
}

h4 {
    color: #7f8c8d;
    font-size: 12pt;
    margin-top: 15px;
    page-break-after: avoid;
}

table {
    border-collapse: collapse;
    width: 100%;
    margin: 15px 0;
    font-size: 10pt;
    page-break-inside: avoid;
}

th {
    background-color: #3498db;
    color: white;
    padding: 10px;
    text-align: left;
    font-weight: bold;
}

td {
    padding: 8px 10px;
    border: 1px solid #ddd;
}

tr:nth-child(even) {
    background-color: #f2f2f2;
}

tr:hover {
    background-color: #e8f4f8;
}

code {
    background-color: #f4f4f4;
    padding: 2px 6px;
    border-radius: 3px;
    font-family: 'Consolas', monospace;
    font-size: 10pt;
    color: #c0392b;
}

pre {
    background-color: #2d2d2d;
    color: #f8f8f2;
    padding: 15px;
    border-radius: 5px;
    overflow-x: auto;
    font-family: 'Consolas', monospace;
    font-size: 9pt;
    line-height: 1.4;
    page-break-inside: avoid;
    margin: 15px 0;
}

pre code {
    background-color: transparent;
    color: #f8f8f2;
    padding: 0;
}

blockquote {
    border-left: 4px solid #3498db;
    margin: 15px 0;
    padding: 10px 20px;
    background-color: #ecf0f1;
    font-style: italic;
}

strong {
    color: #2c3e50;
}

hr {
    border: none;
    border-top: 2px solid #bdc3c7;
    margin: 30px 0;
}

ul, ol {
    margin: 10px 0;
    padding-left: 30px;
}

li {
    margin: 5px 0;
}

a {
    color: #3498db;
    text-decoration: none;
}

p {
    margin: 10px 0;
}

.title-page {
    text-align: center;
    padding-top: 200px;
}

.title-page h1 {
    font-size: 32pt;
    border: none;
    color: #2c3e50;
    page-break-before: avoid;
}

.title-page h2 {
    font-size: 18pt;
    border: none;
    color: #7f8c8d;
}

.cover-logo {
    font-size: 48pt;
    color: #3498db;
    margin-bottom: 30px;
}
"""

def combine_markdown_files(folder_path):
    """Combine all markdown files in order"""
    
    # Order of files
    files_order = [
        "01-Course-Overview.md",
        "02-Complete-40-Day-Roadmap.md",
        "03-Excel-Module.md",
        "04-Advanced-Excel-Projects.md",
        "05-Power-BI-Fundamentals.md",
        "06-Data-Modeling.md",
        "07-DAX-Complete-Guide.md",
        "08-Power-BI-Dashboard-Projects.md",
        "09-Datasets.md",
        "10-Interview-Preparation.md",
        "11-Resume-Preparation.md",
        "12-Mock-Interview-Guide.md",
        "13-Industry-Best-Practices.md",
        "14-Capstone-Project.md"
    ]
    
    combined_content = ""
    
    # Add title page
    combined_content += """# Excel + Power BI for Data Analyst

## Complete Training Manual

### 40-Day Industry-Ready Program

---

**For:** Data Analyst, MIS Executive, Reporting Analyst, Business Analyst, Power BI Developer

**Experience Level:** 0-1 Year

---

"""
    
    for filename in files_order:
        filepath = os.path.join(folder_path, filename)
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
                combined_content += content + "\n\n\\newpage\n\n"
            print(f"✓ Added: {filename}")
        else:
            print(f"✗ Missing: {filename}")
    
    return combined_content

def markdown_to_pdf(md_content, output_path):
    """Convert markdown to PDF"""
    
    # Convert markdown to HTML
    html_content = markdown.markdown(
        md_content,
        extensions=['tables', 'fenced_code', 'codehilite', 'toc']
    )
    
    # Create full HTML with CSS
    full_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>{CSS_STYLE}</style>
    </head>
    <body>
        {html_content}
    </body>
    </html>
    """
    
    # Generate PDF
    HTML(string=full_html).write_pdf(output_path)
    print(f"\n✓ PDF generated: {output_path}")

def main():
    # Paths
    folder_path = r"C:\Users\Administrator\OneDrive\文档\PowerBI\Training-Documentation"
    output_pdf = r"C:\Users\Administrator\OneDrive\文档\PowerBI\Training-Documentation\Excel_PowerBI_Training_Manual.pdf"
    
    print("=" * 60)
    print("EXCEL + POWER BI TRAINING MANUAL - PDF GENERATOR")
    print("=" * 60)
    print()
    
    # Combine markdown files
    print("Combining markdown files...")
    print("-" * 40)
    combined_md = combine_markdown_files(folder_path)
    
    # Generate PDF
    print("-" * 40)
    print("Generating PDF...")
    markdown_to_pdf(combined_md, output_pdf)
    
    print("=" * 60)
    print("COMPLETE!")
    print("=" * 60)

if __name__ == "__main__":
    main()
