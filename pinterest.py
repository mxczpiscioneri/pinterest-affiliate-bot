"""Módulo para publicar no Pinterest (API v5) ou exportar o pacote diário."""

import base64
import csv
import json
from pathlib import Path
import requests


PINTEREST_API_URL = "https://api.pinterest.com/v5/pins"


def publish_pin(
    access_token: str,
    board_id: str,
    title: str,
    description: str,
    link: str,
    image_path: Path,
) -> dict:
    """Publica um Pin na API v5 do Pinterest usando imagem local em base64."""
    with open(image_path, "rb") as f:
        img_b64 = base64.b64encode(f.read()).decode("utf-8")

    payload = {
        "board_id": board_id,
        "title": title[:100],
        "description": description[:500],
        "link": link,
        "media_source": {
            "source_type": "image_base64",
            "content_type": "image/png",
            "data": img_b64,
        },
    }
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json",
    }
    resp = requests.post(PINTEREST_API_URL, json=payload, headers=headers, timeout=30)
    resp.raise_for_status()
    return resp.json()


def export_daily_package(output_dir: Path, pins: list[dict]) -> None:
    """Salva pins.json e pins.csv na pasta do dia para revisão ou upload manual."""
    output_dir.mkdir(parents=True, exist_ok=True)

    json_path = output_dir / "pins.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(pins, f, ensure_ascii=False, indent=2)

    csv_path = output_dir / "pins.csv"
    if pins:
        fieldnames = list(pins[0].keys())
        with open(csv_path, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(pins)
