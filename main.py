# main.py
# Entry point for local usage. Simple CLI to test routing.

from src.agent import route_query

def main():
    print("Personalized SmartShopper Assistant (local demo)")
    print("Ketik 'exit' untuk keluar. Contoh: 'Bagaimana cara refund?' atau 'Rekomendasi laptop'\n")
    while True:
        q = input("> ").strip()
        if not q:
            continue
        if q.lower() in ("exit","quit"):
            print("Selesai.")
            break
        res = route_query(q, save=False)
        print('\n== RESPONSE ==')
        if res.get("source")=="common_info":
            print("Jawaban:", res.get("answer"))
        elif res.get("source")=="product_tool":
            print("Rekomendasi:")
            for item in res.get("recommendations",[]):
                print(" - {} | Rp{}".format(item.get("title"), item.get("price")))
        else:
            print(res)
        print('\n')

if __name__ == "__main__":
    main()
