import torch
import faiss
import sys
from sentence_transformers import SentenceTransformer

print(f"---------------------------------------")
print(f"Python Version: {sys.version.split()[0]}")

# 1. Check GPU Access (Critical for Speed)
print(f"PyTorch Version: {torch.__version__}")
if torch.cuda.is_available():
    print(f"✅ GPU DETECTED: {torch.cuda.get_device_name(0)}")
    print(f"   VRAM: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.2f} GB")
    device = "cuda"
else:
    print("❌ GPU NOT DETECTED (System is using CPU)")
    device = "cpu"

# 2. Check Vector Database (CPU is fine here)
print(f"FAISS Version: {faiss.__version__}")
print("✅ FAISS-CPU is active (Standard for local RAG).")

# 3. Test Embedding on GPU
print("Testing Embedding Model on GPU...")
try:
    # Load a tiny model to test GPU offloading
    model = SentenceTransformer('all-MiniLM-L6-v2', device=device)
    embeddings = model.encode(["Hello world"])
    print(f"✅ Model loaded successfully on {model.device}")
except Exception as e:
    print(f"❌ Model load failed: {e}")

print(f"---------------------------------------")
