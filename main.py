#!/usr/bin/env python3
import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from extractor import IDCardExtractor

def main():
    load_dotenv()
    
    api_key = os.getenv('OPENROUTER_API_KEY')
    if not api_key:
        print("Error: OPENROUTER_API_KEY not found in environment variables.")
        print("Please create a .env file with your API key (see .env.example)")
        sys.exit(1)
    
    model = os.getenv('VLM_MODEL', 'opengvlab/internvl3-78b')
    
    print("Indonesian ID Card Information Extractor")
    print("========================================")
    print(f"Using model: {model}\n")
    
    while True:
        image_path = input("Enter the path to your image file (or 'quit' to exit): ").strip()
        
        if image_path.lower() == 'quit':
            print("Goodbye!")
            break
        
        if image_path.startswith('"') and image_path.endswith('"'):
            image_path = image_path[1:-1]
        if image_path.startswith("'") and image_path.endswith("'"):
            image_path = image_path[1:-1]
        
        if not Path(image_path).exists():
            print(f"Error: File '{image_path}' not found. Please try again.\n")
            continue
        
        if not Path(image_path).is_file():
            print(f"Error: '{image_path}' is not a file. Please try again.\n")
            continue
        
        print("\nSelect document type:")
        print("1. KTP (Indonesian National Identity Card)")
        print("2. KK (Family Card)")
        doc_type = input("Enter your choice (1 or 2): ").strip()
        
        if doc_type not in ['1', '2']:
            print("Invalid choice. Please select 1 or 2.\n")
            continue
        
        try:
            extractor = IDCardExtractor(api_key, model)
            print("\nProcessing image... This may take a moment...")
            
            if doc_type == '1':
                result = extractor.extract_ktp(image_path)
                csv_output = extractor.format_ktp_csv(result)
                print("\n=== KTP EXTRACTION RESULTS (CSV) ===")
            else:
                result = extractor.extract_kk(image_path)
                csv_output = extractor.format_kk_csv(result)
                print("\n=== KK EXTRACTION RESULTS (CSV) ===")
            
            print(csv_output)
            
            save = input("\nWould you like to save the results to a CSV file? (y/n): ").strip().lower()
            if save == 'y':
                output_filename = input("Enter filename (without extension): ").strip()
                if not output_filename:
                    output_filename = "extraction_result"
                output_path = f"{output_filename}.csv"
                
                with open(output_path, 'w', encoding='utf-8') as f:
                    f.write(csv_output)
                print(f"Results saved to {output_path}")
            
            print("\n" + "="*40 + "\n")
            
        except Exception as e:
            print(f"Error: {str(e)}")
            print("Please try again.\n")

if __name__ == "__main__":
    main()