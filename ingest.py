import os
import sys
from src.ingest.pdf_parser import PDFParser

# Configuration
DATA_DIR = "data/raw"

def main():
    print("🚀 Starting Ingestion Pipeline (Day 2: Parsing Only)...")
    
    # 1. Initialize the Parser
    parser = PDFParser()
    
    # 2. Find PDF files
    # We check if the directory exists first
    if not os.path.exists(DATA_DIR):
        print(f"! Error: Directory '{DATA_DIR}' does not exist.")
        print("   Run: mkdir -p data/raw")
        return

    files = [f for f in os.listdir(DATA_DIR) if f.endswith(".pdf")]
    
    if not files:
        print(f"!  No PDFs found in {DATA_DIR}.")
        print("   Please download a PDF (e.g., 'Attention Is All You Need') into data/raw/")
        return

    # 3. Process Files
    all_documents = []
    
    for file in files:
        file_path = os.path.join(DATA_DIR, file)
        print(f" Processing: {file}...")
        
        # Parse the PDF
        docs = parser.parse(file_path)
        all_documents.extend(docs)

    # 4. Summary
    print(f"\n Parsing Complete.")
    print(f"-----------------------------------")
    print(f"Total Documents: {len(files)}")
    print(f"Total Pages Extracted: {len(all_documents)}")
    
    if len(all_documents) > 0:
        print(f"Sample Content (Page 1 of first doc):")
        print(f"'{all_documents[0]['page_content'][:100]}...'")
    print(f"-----------------------------------")
    print("Next Step: Implement 'chunker.py' to split these pages into vector-ready chunks.")

if __name__ == "__main__":
    main()
