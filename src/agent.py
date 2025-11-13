# agent.py
# Routing logic between common_info_tool and product_tool.

from .common_info_tool import simple_lookup
from .product_tool import recommend_products
from .mongodb_store import save_interaction

COMMON_KEYWORDS = ["beli","belanja","add to cart","checkout","refund","pengiriman","kirim","kurir","cara pesan","cara membeli","refund","retur","garansi","pengembalian"]

def is_common_info_query(query):
    q = query.lower()
    return any(k in q for k in COMMON_KEYWORDS)

def route_query(query, save=True):
    if is_common_info_query(query):
        result = simple_lookup(query)
    else:
        result = recommend_products(query)
    if save:
        try:
            payload = {"query": query, "result": result}
            save_interaction("interactions", payload)
        except Exception as e:
            # If MongoDB not configured, skip saving but don't fail
            result.setdefault("_save_error", str(e))
    return result

if __name__ == "__main__":
    q1 = "Bagaimana cara refund barang?"
    print(route_query(q1, save=False))
    q2 = "Saya mau rekomendasi laptop untuk kuliah"
    print(route_query(q2, save=False))
