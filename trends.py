"""Módulo para validar buscas e selecionar termos em alta para o Pinterest."""

import json
from google import genai


SEED_CATEGORIES = [
    "unhas postiças",
    "decoração sala pequena",
    "organizador de maquiagem",
    "tapete para sala",
    "luminária quarto",
    "acessórios cabelo",
    "kit skincare",
    "quadros decorativos",
    "espelho orgânico",
    "penteadeira",
]


def get_daily_search_terms(client: genai.Client, limit: int = 10) -> list[str]:
    """Usa o Gemini para gerar/validar termos de busca com alta intenção de compra no Pinterest Brasil."""
    prompt = f"""
    Você é um especialista em SEO e tráfego orgânico no Pinterest Brasil.
    Gere exatamente {limit} termos de busca específicos em português para produtos físicos populares no Pinterest
    (ex: unhas, decoração, casa, organização, beleza, cabelo, iluminação) que tenham:
    1. Alta procura visual no Pinterest.
    2. Preço acessível no Mercado Livre (entre R$ 20 e R$ 90).
    3. Forte intenção de compra por impulso.

    Categorias base para inspiração: {", ".join(SEED_CATEGORIES)}

    Retorne APENAS um JSON válido com uma lista de strings, sem markdown ou explicações.
    Exemplo: ["kit unhas postiças amendoadas", "tapete peludo sala pequena"]
    """
    response = client.models.generate_content(
        model="gemini-4-hydrogen",
        contents=prompt,
    )
    text = response.text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1].rsplit("```", 1)[0].strip()

    terms = json.loads(text)
    return [str(t).strip() for t in terms[:limit]]
