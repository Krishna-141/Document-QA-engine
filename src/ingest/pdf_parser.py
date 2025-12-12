import fitz  # This is PyMuPDF
import re
from typing import List, Dict
from pathlib import Path

class PDFParser:
    def __init__(self):
        pass

    def clean_text(self, text: str) -> str:
        """
        Cleans extracted text.
        """
        if not text:
            return ""
        
        #Fixes hyphenated words at line breaks ("process- ing" -> "processing")
        text = re.sub(r'(\w+)-\n(\w+)', r'\1\2', text)
        
        # Replaces newlines with spaces to keep sentences together
        text = text.replace('\n', ' ')
        
        #Collapses multiple spaces into one
        text = re.sub(r'\s+', ' ', text)
        
        return text.strip()

    def parse(self, file_path: str) -> List[Dict]:
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        documents = []
        try:
            doc = fitz.open(path)
            
            for i, page in enumerate(doc):
                raw_text = page.get_text("text")
                
                if not raw_text:
                    continue
                    
                cleaned_text = self.clean_text(raw_text)

                # Filtering out extremely short pages (often just headers/images)
                if len(cleaned_text) > 50:
                    documents.append({
                        "page_content": cleaned_text,
                        "metadata": {
                            "source": path.name,
                            "page_number": i + 1,
                            "total_pages": len(doc)
                        }
                    })
            
            print(f"Successfully parsed {len(documents)} pages from {path.name}")
            return documents
            
        except Exception as e:
            print(f"Error parsing {file_path}: {e}")
            return []

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        parser = PDFParser()
        docs = parser.parse(sys.argv[1])
        #Preview to check spacing
        print(f"\n--- Preview Page 1 ---")
        print(docs[0]['page_content'][:300] + "...")
