"""Módulo para gerar título SEO, descrição, pasta e imagem única com Gemini."""

import json
from io import BytesIO
from pathlib import Path
from PIL import Image
from google import genai
from google.genai import types


def generate_seo_and_prompt(client: genai.Client, product: dict) -> dict:
    """Gera título SEO, descrição, nome da pasta e prompt de imagem para o Pinterest."""
    prompt = f"""
    Você é um especialista em Pinterest SEO e vendas como afiliado.
    Produto encontrado no Mercado Livre:
    - Título: {product['title']}
    - Preço: R$ {product['price']:.2f}
    - Termo de busca: {product['query']}

    Crie um JSON válido (sem markdown) com as chaves:
    - "title": Título altamente pesquisável para Pinterest (máximo 90 caracteres, em português, com palavras-chave fortes).
    - "description": Descrição persuasiva e otimizada para SEO no Pinterest (150 a 300 caracteres, em português, com call-to-action sutil e 3 a 5 hashtags relevantes no final).
    - "board_name": Nome curto de uma pasta no Pinterest (ex: "Unhas Decoradas", "Decoração Casa").
    - "image_prompt": Prompt em INGLÊS para gerar uma foto estética, realista e viral para Pinterest (vertical, iluminação natural, sem texto na imagem, mostrando o produto "{product['query']}" em uso real).
    """
    response = client.models.generate_content(
        model="gemini-4-hydrogen",
        contents=prompt,
    )
    text = response.text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1].rsplit("```", 1)[0].strip()

    return json.loads(text)


def generate_pin_image(client: genai.Client, image_prompt: str, output_path: Path) -> Path:
    """Gera uma imagem vertical única (3:4) para o Pinterest usando Gemini Image."""
    response = client.models.generate_content(
        model="gemini-3.1-flash-image",
        contents=image_prompt,
        config=types.GenerateContentConfig(
            response_modalities=["IMAGE"],
            image_config=types.ImageConfig(aspect_ratio="3:4"),
        ),
    )
    for part in response.candidates[0].content.parts:
        if part.inline_data is not None:
            image = Image.open(BytesIO(part.inline_data.data))
            output_path.parent.mkdir(parents=True, exist_ok=True)
            image.save(output_path, format="PNG")
            return output_path
    raise RuntimeError("Nenhuma imagem foi retornada pela API do Gemini.")
