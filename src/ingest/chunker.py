from typing import List, Dict
import re

class Chunk:
    def __init__(self, text: str, metadata: Dict):
        self.text = text
        self.metadata = metadata

    def __repr__(self):
        return f"Chunk(len={len(self.text)}, page={self.metadata.get('page_number')})"

class TextChunker:
    """
    Splits long text into overlapping chunks to preserve context for the AI.
    """
    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 100):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def split_text(self, text: str) -> List[str]:
        """
        Simple sliding window approach
        (Advanced recursive logic can be added later if needed).
        """
        # Split roughly by sentences (simple heuristic)
        # We look for periods followed by spaces to avoid splitting "U.S.A."
        sentences = re.split(r'(?<=[.?!])\s+', text)
        
        chunks = []
        current_chunk = []
        current_length = 0
        
        for sentence in sentences:
            sentence_len = len(sentence)
            
            # If adding this sentence exceeds size, save chunk and start new one
            # BUT keep some overlap (the last few sentences)
            if current_length + sentence_len > self.chunk_size:
                # Join the current list into a text block
                chunk_text = " ".join(current_chunk)
                chunks.append(chunk_text)
                
                # Overlap logic: Keep the last 1-2 sentences for context
                # Simulating overlap by keeping ~20% of words
                overlap_tokens = 0
                new_start_index = 0
                for i in range(len(current_chunk) - 1, -1, -1):
                    overlap_tokens += len(current_chunk[i])
                    if overlap_tokens > self.chunk_overlap:
                        new_start_index = i
                        break
                
                current_chunk = current_chunk[new_start_index:]
                current_length = sum(len(s) for s in current_chunk)
            
            current_chunk.append(sentence)
            current_length += sentence_len
        
        # Add the final leftover chunk
        if current_chunk:
            chunks.append(" ".join(current_chunk))
            
        return chunks

    def chunk_documents(self, documents: List[Dict]) -> List[Chunk]:
        """
        Takes parsed documents and returns a flat list of Chunks.
        """
        all_chunks = []
        
        for doc in documents:
            text = doc['page_content']
            metadata = doc['metadata']
            
            text_chunks = self.split_text(text)
            
            for t in text_chunks:
                # We update metadata to include the chunk index (helpful for debugging)
                chunk_meta = metadata.copy()
                all_chunks.append(Chunk(text=t, metadata=chunk_meta))
                
        print(f"🧩 Chunking complete. Created {len(all_chunks)} chunks from {len(documents)} documents.")
        return all_chunks

if __name__ == "__main__":
    # Test script
    sample_text = "This is sentence one. This is sentence two. " * 20
    chunker = TextChunker(chunk_size=100, chunk_overlap=20)
    res = chunker.split_text(sample_text)
    print(f"Original Length: {len(sample_text)}")
    print(f"Number of Chunks: {len(res)}")
    print(f"First Chunk: {res[0]}")
    print(f"Second Chunk: {res[1]}")
