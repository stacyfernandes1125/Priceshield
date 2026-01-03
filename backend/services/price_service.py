import re
from scrapers.flipkart import scrape_flipkart
from scrapers.amazon import scrape_amazon
from scrapers.croma import scrape_croma


# -------------------------------
# Helper: clean ₹ price → float
# -------------------------------
def clean_price(price_str):
    """
    Converts '₹59,900' → 59900.0
    Returns None if invalid
    """
    if not price_str:
        return None

    try:
        price = re.sub(r"[₹, ]", "", price_str)
        return float(price)
    except:
        return None


# --------------------------------
# Main aggregation service
# --------------------------------
def get_prices_from_all_sites(query: str):
    results = []

    print(f"🔍 Searching prices for: {query}")


    # ---------------- Flipkart ----------------
    try:
        fk_data = scrape_flipkart(query)
        for p in fk_data.get("products", []):
            numeric_price = clean_price(p.get("price"))
            if numeric_price is None:
                continue

            results.append({
                "site": "Flipkart",
                "title": p.get("title"),
                "price": p.get("price"),
                "rating": p.get("rating"),
                "url": p.get("url"),
                "numeric_price": numeric_price
            })
    except Exception as e:
        print("Flipkart failed:", e)

    # ---------------- Amazon ----------------
    try:
        amz_data = scrape_amazon(query)
        for p in amz_data.get("products", []):
            numeric_price = clean_price(p.get("price"))
            if numeric_price is None:
                continue

            results.append({
                "site": "Amazon",
                "title": p.get("title"),
                "price": p.get("price"),
                "rating": p.get("rating"),
                "url": p.get("url"),
                "numeric_price": numeric_price
            })
    except Exception as e:
        print("Amazon failed:", e)

    # ---------------- Croma ----------------
    try:
        cr_data = scrape_croma(query)
        for p in cr_data.get("products", []):
            numeric_price = clean_price(p.get("price"))
            if numeric_price is None:
                continue

            results.append({
                "site": "Croma",
                "title": p.get("title"),
                "price": p.get("price"),
                "rating": p.get("rating"),
                "url": p.get("url"),
                "numeric_price": numeric_price
            })
    except Exception as e:
        print("Croma failed:", e)

    # ---------------- Final response ----------------
    if not results:
        return {
            "product": query,
            "total_sources": 0,
            "valid_sources": 0,
            "best_price": None,
            "best_price_value": None,
            "best_site": None,
            "results": []
        }

    best = min(results, key=lambda x: x["numeric_price"])

    return {
        "product": query,
        "total_sources": len(results),
        "valid_sources": len(results),
        "best_price": best["price"],
        "best_price_value": best["numeric_price"],
        "best_site": best["site"],
        "results": results
    }
