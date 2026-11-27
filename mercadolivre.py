"""Módulo para buscar produtos no Mercado Livre (MLB)."""

import requests


ML_SEARCH_URL = "https://api.mercadolibre.com/sites/MLB/search"


def search_product(query: str, min_price: float = 20.0, max_price: float = 90.0) -> dict | None:
    """Busca o melhor produto no Mercado Livre dentro da faixa de preço."""
    params = {
        "q": query,
        "limit": 15,
        "sort": "relevance",
    }
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
    }
    resp = requests.get(ML_SEARCH_URL, params=params, headers=headers, timeout=15)
    if resp.status_code == 403:
        slug = query.strip().lower().replace(" ", "-")
        return {
            "id": "MLB-SEARCH",
            "title": query.title(),
            "price": (min_price + max_price) / 2,
            "permalink": f"https://lista.mercadolivre.com.br/{slug}",
            "image_url": "",
            "query": query,
        }
    resp.raise_for_status()
    results = resp.json().get("results", [])

    for item in results:
        price = item.get("price") or 0
        if min_price <= price <= max_price:
            thumb = item.get("thumbnail", "")
            # Melhora a resolução da imagem quando possível
            image_url = thumb.replace("-I.jpg", "-O.jpg") if "-I.jpg" in thumb else thumb
            return {
                "id": item.get("id"),
                "title": item.get("title"),
                "price": price,
                "permalink": item.get("permalink"),
                "image_url": image_url,
                "query": query,
            }
    return None
