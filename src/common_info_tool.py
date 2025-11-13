# common_info_tool.py
# Pipeline sederhana menggunakan file JSON sebagai knowledge base.
# Ini adalah template: gunakan Haystack/embedding/retriever/generator sesuai kebutuhan di implementasi final.

import json
from pathlib import Path

def load_common_info(path=None):
    if path is None:
        path = Path(__file__).parent.parent / "data" / "common_info.json"
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    # Convert to simple list of dicts
    return data

def simple_lookup(query, kb=None):
    """A very small fuzzy lookup: returns the best matching QnA from KB based on keyword overlap."""
    if kb is None:
        kb = load_common_info()
    q = query.lower()
    best = None
    best_score = 0
    for item in kb:
        question = item.get("question","").lower()
        # score by overlapping words
        score = sum(1 for w in question.split() if w in q)
        if score > best_score:
            best_score = score
            best = item
    if best and best_score>0:
        return {"source":"common_info", "answer": best["answer"], "matched_question": best["question"]}
    # fallback generic answers
    return {"source":"common_info", "answer": "Maaf, saya belum menemukan jawaban spesifik. Mohon jelaskan lebih detail (mis. 'cara refund barang elektronik').", "matched_question": None}

if __name__ == "__main__":
    kb = load_common_info()
    print(simple_lookup("Bagaimana cara refund?", kb))
