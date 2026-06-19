import markdown
import os

def combine_markdown_files(folder_path):
    """Combine all markdown files in order"""
    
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
    
    combined_content = """# Excel + Power BI for Data Analyst
## Complete Training Manual
### 40-Day Industry-Ready Program

---

**Target Audience:** Data Analyst, MIS Executive, Reporting Analyst, Business Analyst, Power BI Developer

**Experience Level:** 0-1 Year

**Duration:** 40 Days

---

"""
    
    for filename in files_order:
        filepath = os.path.join(folder_path, filename)
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
                combined_content += content + "\n\n<div style='page-break-after: always;'></div>\n\n"
            print(f"Added: {filename}")
    
    return combined_content

def markdown_to_html(md_content, output_path):
    """Convert markdown to styled HTML"""
    
    html_content = markdown.markdown(
        md_content,
        extensions=['tables', 'fenced_code', 'toc']
    )
    
    full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Excel + Power BI Training Manual</title>
    <style>
        @page {{
            size: A4;
            margin: 2cm;
        }}
        
        * {{
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            font-size: 11pt;
            line-height: 1.6;
            color: #333;
            max-width: 100%;
            margin: 0;
            padding: 20px;
        }}
        
        @media print {{
            body {{
                padding: 0;
            }}
            h1 {{
                page-break-before: always;
            }}
            h1:first-of-type {{
                page-break-before: avoid;
            }}
            table {{
                page-break-inside: avoid;
            }}
            pre {{
                page-break-inside: avoid;
            }}
        }}
        
        h1 {{
            color: #2c3e50;
            font-size: 24pt;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
            margin-top: 30px;
        }}
        
        h2 {{
            color: #2980b9;
            font-size: 18pt;
            border-bottom: 2px solid #bdc3c7;
            padding-bottom: 8px;
            margin-top: 25px;
        }}
        
        h3 {{
            color: #34495e;
            font-size: 14pt;
            margin-top: 20px;
        }}
        
        h4 {{
            color: #7f8c8d;
            font-size: 12pt;
            margin-top: 15px;
        }}
        
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 15px 0;
            font-size: 10pt;
        }}
        
        th {{
            background-color: #3498db;
            color: white;
            padding: 10px;
            text-align: left;
            font-weight: bold;
        }}
        
        td {{
            padding: 8px 10px;
            border: 1px solid #ddd;
        }}
        
        tr:nth-child(even) {{
            background-color: #f2f2f2;
        }}
        
        tr:hover {{
            background-color: #e8f4f8;
        }}
        
        code {{
            background-color: #f4f4f4;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Consolas', 'Courier New', monospace;
            font-size: 10pt;
            color: #c0392b;
        }}
        
        pre {{
            background-color: #2d2d2d;
            color: #f8f8f2;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
            font-family: 'Consolas', 'Courier New', monospace;
            font-size: 9pt;
            line-height: 1.4;
            margin: 15px 0;
        }}
        
        pre code {{
            background-color: transparent;
            color: #f8f8f2;
            padding: 0;
        }}
        
        blockquote {{
            border-left: 4px solid #3498db;
            margin: 15px 0;
            padding: 10px 20px;
            background-color: #ecf0f1;
            font-style: italic;
        }}
        
        strong {{
            color: #2c3e50;
        }}
        
        hr {{
            border: none;
            border-top: 2px solid #bdc3c7;
            margin: 30px 0;
        }}
        
        ul, ol {{
            margin: 10px 0;
            padding-left: 30px;
        }}
        
        li {{
            margin: 5px 0;
        }}
        
        a {{
            color: #3498db;
            text-decoration: none;
        }}
        
        p {{
            margin: 10px 0;
        }}
        
        .print-button {{
            position: fixed;
            top: 20px;
            right: 20px;
            background-color: #3498db;
            color: white;
            padding: 15px 30px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 14pt;
            box-shadow: 0 4px 6px rgba(0,0,0,0.2);
            z-index: 1000;
        }}
        
        .print-button:hover {{
            background-color: #2980b9;
        }}
    </style>
</head>
<body>
    <button class="print-button" onclick="window.print()">Print / Save as PDF</button>
    {html_content}
</body>
</html>"""
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(full_html)
    
    print("HTML file created successfully")

def main():
    folder_path = os.path.dirname(os.path.abspath(__file__))
    output_html = os.path.join(folder_path, "Training_Manual.html")
    
    print("=" * 60)
    print("EXCEL + POWER BI TRAINING MANUAL - HTML GENERATOR")
    print("=" * 60)
    print()
    
    print("Combining markdown files...")
    print("-" * 40)
    combined_md = combine_markdown_files(folder_path)
    
    print("-" * 40)
    print("Generating HTML...")
    markdown_to_html(combined_md, output_html)
    
    print("=" * 60)
    print("COMPLETE!")
    print("=" * 60)
    print()
    print("To create PDF:")
    print("1. Open the HTML file in your browser")
    print("2. Click the 'Print / Save as PDF' button")
    print("3. Select 'Save as PDF' as the destination")
    print("4. Click Save")

if __name__ == "__main__":
    main()
