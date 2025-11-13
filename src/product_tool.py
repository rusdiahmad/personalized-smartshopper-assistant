# product_tool.py
# Template dummy untuk product recommendation tool.
# Ganti dengan implementasi asli yang sudah kamu punya atau integrasikan datasource yang tersedia.

def recommend_products(query):
    """Return a small dummy product recommendation list for demonstration."""
    # Very simple keyword mapping
    if "laptop" in query.lower():
        items = [
            {"id": "P001", "title": "Laptop A - 8GB RAM", "price": 6000000},
            {"id": "P002", "title": "Laptop B - 16GB RAM", "price": 8500000},
        ]
    else:
        items = [
            {"id": "P010", "title": "Produk Populer 1", "price": 120000},
            {"id": "P011", "title": "Produk Populer 2", "price": 95000},
        ]
    return {"source":"product_tool", "query": query, "recommendations": items}

if __name__ == "__main__":
    print(recommend_products("Saya mau beli laptop")) 
