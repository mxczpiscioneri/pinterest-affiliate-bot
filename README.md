# Pinterest Affiliate Bot (Gemini + Mercado Livre)

Automação diária para gerar **10 pins por dia** baseados em buscas em alta no Pinterest, produtos do Mercado Livre, imagem única gerada por IA (Gemini) e título/descrição otimizados para SEO.

## Como funciona

1. **Validar busca (`trends.py`)**: Coleta sugestões de busca do Pinterest e usa o Gemini para selecionar termos com alta intenção de compra.
2. **Procurar produto (`mercadolivre.py`)**: Busca produtos no Mercado Livre (`MLB`) dentro da faixa de preço configurada (`MIN_PRICE` a `MAX_PRICE`).
3. **Criar imagem e SEO (`generator.py`)**: Gera uma imagem única com Gemini/Imagen e cria Título, Descrição SEO e sugestão de Pasta.
4. **Publicar ou Exportar (`pinterest.py`)**: Salva o pacote diário em `output/YYYY-MM-DD/` (`pins.json`, `pins.csv` e imagens) e, se `PINTEREST_ACCESS_TOKEN` estiver configurado, publica automaticamente via Pinterest API v5.

## Instalação e Uso

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py --limit 10
```

Para testar apenas 1 pin sem publicar no Pinterest:
```bash
python main.py --limit 1 --no-publish
```
