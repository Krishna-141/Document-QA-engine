import os
import json
from src.ingest.pdf_parser import PDFParser
from src.ingest.chunker import TextChunker

# Configuration
DATA_DIR = "data/raw"
OUTPUT_FILE = "data/processed/chunks.json"

def main():
    print("🚀 Starting Ingestion Pipeline...")
    
    # 1. Parse
    parser = PDFParser()
    files = [f for f in os.listdir(DATA_DIR) if f.endswith(".pdf")]
    
    if not files:
        print(f"⚠️  No PDFs found in {DATA_DIR}.")
        return

    all_documents = []
    for file in files:
        file_path = os.path.join(DATA_DIR, file)
        print(f"📄 Processing: {file}...")
        docs = parser.parse(file_path)
        all_documents.extend(docs)

    # 2. Chunk
    print("\n🔪 Starting Chunking...")
    chunker = TextChunker(chunk_size=500, chunk_overlap=100)
    all_chunks = chunker.chunk_documents(all_documents)
    
    # 3. Save to Disk (Intermediate step before Embedding)
    print(f"\n💾 Saving {len(all_chunks)} chunks to {OUTPUT_FILE}...")
    
    # Convert Chunk objects to dicts for JSON saving
    data_to_save = [
        {"text": c.text, "metadata": c.metadata} 
        for c in all_chunks
    ]
    
    with open(OUTPUT_FILE, 'w') as f:
        json.dump(data_to_save, f, indent=2)
        
    print("✅ Ingestion & Chunking Complete!")

if __name__ == "__main__":
    main()
