"""Orquestrador diário: valida buscas, busca produtos no ML, gera imagem/SEO e publica."""

import argparse
import os
from datetime import date
from pathlib import Path
from dotenv import load_dotenv
from google import genai

from trends import get_daily_search_terms
from mercadolivre import search_product
from generator import generate_seo_and_prompt, generate_pin_image
from pinterest import publish_pin, export_daily_package


def main() -> None:
    load_dotenv()

    parser = argparse.ArgumentParser(description="Gerador diário de Pins para afiliados.")
    parser.add_argument("--limit", type=int, default=int(os.getenv("DAILY_LIMIT", 10)), help="Quantidade de pins por dia")
    parser.add_argument("--no-publish", action="store_true", help="Apenas gera o pacote local sem publicar na API do Pinterest")
    args = parser.parse_args()

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY não configurada no .env")

    min_price = float(os.getenv("MIN_PRICE", 20))
    max_price = float(os.getenv("MAX_PRICE", 90))
    pinterest_token = os.getenv("PINTEREST_ACCESS_TOKEN", "").strip()
    pinterest_board = os.getenv("PINTEREST_BOARD_ID", "").strip()

    client = genai.Client(api_key=api_key)
    today_dir = Path("output") / date.today().isoformat()

    print(f"[1/4] Validando {args.limit} termos de busca em alta no Pinterest...")
    terms = get_daily_search_terms(client, limit=args.limit)
    print(f"Termos selecionados: {terms}\n")

    pins_results = []
    for idx, term in enumerate(terms, start=1):
        print(f"--- Pin {idx}/{len(terms)}: '{term}' ---")
        product = search_product(term, min_price=min_price, max_price=max_price)
        if not product:
            print(f"  [!] Nenhum produto encontrado entre R$ {min_price} e R$ {max_price}. Pulando.")
            continue

        print(f"  [2/4] Produto ML: {product['title']} (R$ {product['price']:.2f})")
        seo = generate_seo_and_prompt(client, product)

        img_path = today_dir / f"pin_{idx:02d}.png"
        print(f"  [3/4] Gerando imagem única com Gemini/Imagen em {img_path}...")
        generate_pin_image(client, seo["image_prompt"], img_path)

        pin_data = {
            "index": idx,
            "query": term,
            "product_title": product["title"],
            "price": product["price"],
            "product_url": product["permalink"],
            "affiliate_url": product["permalink"],  # Substitua pelo link curto de afiliado se necessário
            "pin_title": seo["title"],
            "pin_description": seo["description"],
            "board_name": seo["board_name"],
            "image_path": str(img_path),
            "published": False,
        }

        if not args.no_publish and pinterest_token and pinterest_board:
            print("  [4/4] Publicando no Pinterest...")
            try:
                publish_pin(
                    access_token=pinterest_token,
                    board_id=pinterest_board,
                    title=seo["title"],
                    description=seo["description"],
                    link=pin_data["affiliate_url"],
                    image_path=img_path,
                )
                pin_data["published"] = True
                print("  [OK] Pin publicado com sucesso!")
            except Exception as exc:
                print(f"  [Erro] Falha ao publicar no Pinterest: {exc}")
        else:
            print("  [4/4] Publicação automática desativada ou token não configurado. Salvo no pacote local.")

        pins_results.append(pin_data)

    export_daily_package(today_dir, pins_results)
    print(f"\nConcluído! {len(pins_results)} pins salvos em: {today_dir.resolve()}")


if __name__ == "__main__":
    main()
