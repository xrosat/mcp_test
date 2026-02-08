# MCP Example (Python)

Minimální funkční příklad **Model Context Protocol (MCP)** v Pythonu: MCP server vystavující nástroje (tools) a klient, který se k serveru připojí přes HTTP (Streamable HTTP) a nástroje volá. Bez LLM – pouze ukázka protokolu.

## Co je MCP?

[MCP](https://modelcontextprotocol.io) standardizuje způsob, jak aplikace poskytují kontext (zdroje, nástroje, šablony) pro LLM. Tento projekt ukazuje pouze **tools** přes transport **Streamable HTTP** (server běží jako HTTP server, klient se připojí na URL).

## Požadavky

- **Python 3.10+**

## Instalace

Z kořene projektu:

```bash
pip install mcp
```

Nebo s [uv](https://github.com/astral-sh/uv):

```bash
uv sync
```

## Spuštění

### 1. Spusťte server

V prvním terminálu spusťte HTTP server (endpoint `http://127.0.0.1:8000/mcp`):

```bash
python server.py
```

Pro testování v [MCP Inspectoru](https://github.com/modelcontextprotocol/inspector) se připojte na tuto URL.

### 2. Spusťte klienta

Ve druhém terminálu spusťte klienta (server musí být již spuštěn):

```bash
python client.py
```

Výstup: seznam dostupných nástrojů a výsledky volání `add(2, 3)`, `multiply(4, 5)` a `get_current_time()`.

## Struktura projektu

- **`server.py`** – MCP server (FastMCP) s nástroji: `add`, `multiply`, `get_current_time`; běží jako HTTP server na portu 8000
- **`client.py`** – asyncio klient: `streamable_http_client` + `ClientSession`; připojí se na `http://127.0.0.1:8000/mcp`, volá `list_tools()` a `call_tool()`
- **`pyproject.toml`** – závislost na balíčku `mcp`

## SDK

Použitý je oficiální [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) (balíček `mcp` na PyPI).
