# Pinterest Affiliate Bot (Gemini 4 + Mercado Livre)

Automação diária em Python para **validar buscas em alta no Pinterest**, **encontrar produtos acessíveis no Mercado Livre**, **gerar imagens únicas com IA**, **criar títulos e descrições otimizados para SEO** e **publicar (ou exportar) 10 pins por dia** para vendas como afiliado sem precisar aparecer.

---

## Motivação e Propósito

O Pinterest funciona como um motor de busca visual: milhões de pessoas pesquisam ideias de decoração, beleza, unhas, organização e casa com alta intenção de compra.

A estratégia consiste em:
1. Descobrir o que as pessoas estão **pesquisando agora** no Pinterest.
2. Associar essas buscas a **produtos de ticket acessível** (ex: R\$ 20 a R\$ 90) no Mercado Livre para maximizar a conversão em escala.
3. Criar **imagens únicas geradas por IA** (evitando metadados duplicados de imagens repostadas).
4. Otimizar **Título, Descrição e Pasta (Board)** com foco em SEO para aparecer nas buscas orgânicas.
5. Publicar com consistência (**10 pins por dia**) contendo o link de afiliado.

---

## Referência

Este projeto foi inspirado na estratégia apresentada no vídeo:
- **YouTube:** https://www.youtube.com/watch?v=Wu1UseTJVMc

---

## O que tem no repositório

| Arquivo | Função |
| --- | --- |
| `main.py` | Orquestrador CLI do pipeline diário (`--limit`, `--no-publish`). |
| `trends.py` | Usa o `gemini-4-hydrogen` para validar e selecionar termos de busca com alta intenção de compra no Pinterest Brasil. |
| `mercadolivre.py` | Busca produtos no Mercado Livre (`MLB`) dentro da faixa de preço configurada (`MIN_PRICE` a `MAX_PRICE`), com fallback para URL de busca caso a API pública retorne `403`. |
| `generator.py` | Gera Título SEO, Descrição, Pasta sugerida (`gemini-4-hydrogen`) e imagem vertical `3:4` única (`gemini-3.1-flash-image`). |
| `pinterest.py` | Exporta o pacote diário (`output/YYYY-MM-DD/pins.json` e `pins.csv`) e publica automaticamente via **Pinterest API v5** quando configurado. |
| `requirements.txt` | Dependências Python do projeto (`google-genai`, `requests`, `python-dotenv`, `Pillow`). |
| `.env.example` | Modelo das variáveis de ambiente necessárias. |

---

## Instalação e Configuração

```bash
git clone https://github.com/mxczpiscioneri/pinterest-affiliate-bot.git
cd pinterest-affiliate-bot

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
```

Edite o `.env` com suas credenciais:
- `GEMINI_API_KEY`: sua chave da API do Google AI Studio.
- `PINTEREST_ACCESS_TOKEN` e `PINTEREST_BOARD_ID` *(opcionais)*: para publicação automática via Pinterest API v5.
- `MIN_PRICE` / `MAX_PRICE`: faixa de preço dos produtos (padrão `20` a `90`).
- `DAILY_LIMIT`: quantidade de pins por execução (padrão `10`).

---

## Como usar

**Gerar pacote local (para revisar e postar manualmente):**
```bash
.venv/bin/python main.py --limit 10 --no-publish
```

**Testar apenas 1 pin:**
```bash
.venv/bin/python main.py --limit 1 --no-publish
```

Os arquivos gerados ficam salvos em `output/YYYY-MM-DD/` (`pin_01.png`, `pins.json` e `pins.csv`).
