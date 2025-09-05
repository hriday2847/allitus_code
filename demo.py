#!/usr/bin/env python3
"""
Demo script showing how to use the PDF parser programmatically.
"""

import json
from pdf_parser import PDFParser

def main():
    """Demonstrate PDF parsing functionality."""
    
    print("PDF Parser Demo")
    print("=" * 50)
    
    # Parse the fund factsheet
    pdf_file = "fund_factsheet.pdf"
    output_file = "demo_output.json"
    
    print(f"Parsing {pdf_file}...")
    
    try:
        with PDFParser(pdf_file) as parser:
            # Extract content
            data = parser.parse_pdf()
            
            # Save to JSON
            parser.save_json(data, output_file)
            
            # Display summary information
            print(f"\n📄 Document: {data['document_info']['filename']}")
            print(f"📑 Total pages: {data['document_info']['total_pages']}")
            
            # Count content types across all pages
            content_counts = {"paragraph": 0, "table": 0, "chart": 0}
            
            for page in data["pages"]:
                for item in page["content"]:
                    content_type = item.get("type", "unknown")
                    if content_type in content_counts:
                        content_counts[content_type] += 1
            
            print("\n📊 Content Summary:")
            print(f"   📝 Paragraphs: {content_counts['paragraph']}")
            print(f"   📋 Tables: {content_counts['table']}")
            print(f"   🖼️  Charts/Images: {content_counts['chart']}")
            
            # Show sample content from first page
            first_page = data["pages"][0]
            print(f"\n🔍 Sample content from page 1:")
            
            for i, item in enumerate(first_page["content"][:3]):  # Show first 3 items
                print(f"\n   Item {i+1}:")
                print(f"   Type: {item['type']}")
                if item.get('section'):
                    print(f"   Section: {item['section']}")
                
                if item['type'] == 'paragraph' and item.get('text'):
                    text = item['text'][:100] + "..." if len(item['text']) > 100 else item['text']
                    print(f"   Text: {text}")
                elif item['type'] == 'table' and item.get('table_data'):
                    rows = len(item['table_data'])
                    cols = len(item['table_data'][0]) if item['table_data'] else 0
                    print(f"   Table size: {rows} rows × {cols} columns")
                elif item['type'] == 'chart':
                    print(f"   Description: {item.get('description', 'N/A')}")
            
            print(f"\n✅ Complete output saved to: {output_file}")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())

