# Curl příkazy pro ověření server.py (HTTP)

Nejprve spusťte server: `python server.py` (běží na `http://127.0.0.1:8000/mcp`).

MCP používá JSON-RPC 2.0. První požadavek musí být `initialize`; server v odpovědi vrátí hlavičku `mcp-session-id`, kterou je potřeba posílat u dalších požadavků.

---

## 1. Initialize (vytvoření relace)

Bez hlavičky session ID. Z odpovědi si zapište hlavičku **mcp-session-id** pro další příkazy.

**Bash / Git Bash / WSL (Linux):**
```bash
curl -i -X POST http://127.0.0.1:8000/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"curl-test","version":"1.0"}}}'
```

**PowerShell (Windows):**
```powershell
curl.exe -i -X POST http://127.0.0.1:8000/mcp `
  -H "Content-Type: application/json" `
  -H "Accept: application/json, text/event-stream" `
  -d "{\"jsonrpc\":\"2.0\",\"id\":1,\"method\":\"initialize\",\"params\":{\"protocolVersion\":\"2025-03-26\",\"capabilities\":{},\"clientInfo\":{\"name\":\"curl-test\",\"version\":\"1.0\"}}}"
```

---

Očekávaná odpověď:
 {"jsonrpc":"2.0","id":1,"result":{"protocolVersion":"2025-03-26","capabilities":{"experimental":{},"prompts":{"listChanged":false},"resources":{"subscribe":false,"listChanged":false},"tools":{"listChanged":false}},"serverInfo":{"name":"Example Server","version":"1.26.0"}}}


## 2. Seznam nástrojů (tools/list)

Nahraďte `SESSION_ID` hodnotou z hlavičky `mcp-session-id` z kroku 1.

**Bash / Git Bash / WSL:**
```bash
curl -s -X POST http://127.0.0.1:8000/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "mcp-session-id: SESSION_ID" \
  -H "mcp-protocol-version: 2025-03-26" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}'
```

**PowerShell:**
```powershell
curl.exe -s -X POST http://127.0.0.1:8000/mcp `
  -H "Content-Type: application/json" `
  -H "Accept: application/json, text/event-stream" `
  -H "mcp-session-id: SESSION_ID" `
  -H "mcp-protocol-version: 2025-03-26" `
  -d "{\"jsonrpc\":\"2.0\",\"id\":2,\"method\":\"tools/list\",\"params\":{}}"
```

---

{"jsonrpc":"2.0","id":2,"result":{"tools":[{"name":"add","description":"Add two numbers and return the sum.","inputSchema":{"properties":{"a":{"title":"A","type":"integer"},"b":{"title":"B","type":"integer"}},"required":["a","b"],"title":"addArguments","type":"object"},"outputSchema":{"properties":{"result":{"title":"Result","type":"integer"}},"required":["result"],"title":"addOutput","type":"object"}},{"name":"multiply","description":"Multiply two numbers and return the product.","inputSchema":{"properties":{"a":{"title":"A","type":"integer"},"b":{"title":"B","type":"integer"}},"required":["a","b"],"title":"multiplyArguments","type":"object"},"outputSchema":{"properties":{"result":{"title":"Result","type":"integer"}},"required":["result"],"title":"multiplyOutput","type":"object"}},{"name":"get_current_time","description":"Return the current date and time in ISO format.","inputSchema":{"properties":{},"title":"get_current_timeArguments","type":"object"},"outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"title":"get_current_timeOutput","type":"object"}}]}}


## 3. Volání nástroje – add

**Bash / Git Bash / WSL:**
```bash
curl -s -X POST http://127.0.0.1:8000/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "mcp-session-id: SESSION_ID" \
  -H "mcp-protocol-version: 2025-03-26" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add","arguments":{"a":2,"b":3}}}'
```

**PowerShell:**
```powershell
curl.exe -s -X POST http://127.0.0.1:8000/mcp `
  -H "Content-Type: application/json" `
  -H "Accept: application/json, text/event-stream" `
  -H "mcp-session-id: SESSION_ID" `
  -H "mcp-protocol-version: 2025-03-26" `
  -d "{\"jsonrpc\":\"2.0\",\"id\":3,\"method\":\"tools/call\",\"params\":{\"name\":\"add\",\"arguments\":{\"a\":2,\"b\":3}}}"
```

Očekávaný výsledek: `"content":[{"type":"text","text":"5"}]` (2+3=5).

---

## 4. Volání nástroje – multiply

**Bash / Git Bash / WSL:**
```bash
curl -s -X POST http://127.0.0.1:8000/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "mcp-session-id: SESSION_ID" \
  -H "mcp-protocol-version: 2025-03-26" \
  -d '{"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"multiply","arguments":{"a":4,"b":5}}}'
```

Očekávaný výsledek: `"content":[{"type":"text","text":"20"}]`.

---

## 5. Volání nástroje – get_current_time

**Bash / Git Bash / WSL:**
```bash
curl -s -X POST http://127.0.0.1:8000/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "mcp-session-id: SESSION_ID" \
  -H "mcp-protocol-version: 2025-03-26" \
  -d '{"jsonrpc":"2.0","id":5,"method":"tools/call","params":{"name":"get_current_time","arguments":{}}}'
```

---

## Jednodušší testování: JSON odpovědi

Výchozí režim serveru vrací odpovědi jako **SSE stream** (text/event-stream). Pokud chcete čistou JSON odpověď v těle (vhodné pro curl), zapněte JSON režim v `server.py` v konstruktoru FastMCP:

```python
mcp = FastMCP(name="Example Server", json_response=True)
```

Pak stačí hlavička `Accept: application/json` a odpověď přijde jako jeden JSON blok bez SSE.

---

## Automatické vytažení SESSION_ID (Bash)

```bash
# Initialize a uložení session ID z hlavičky
RESP=$(curl -s -i -X POST http://127.0.0.1:8000/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"curl-test","version":"1.0"}}}')
SESSION_ID=$(echo "$RESP" | grep -i "mcp-session-id:" | cut -d' ' -f2 | tr -d '\r')
echo "Session ID: $SESSION_ID"

# tools/list
curl -s -X POST http://127.0.0.1:8000/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "mcp-session-id: $SESSION_ID" \
  -H "mcp-protocol-version: 2025-03-26" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}'
```
