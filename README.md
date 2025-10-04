# Simple FastAPI + MCP + Gemini CLI Demo

Video
https://drive.google.com/file/d/1Eu4Cm78XYP3vP1GNpWaKmjtq1DgRHtqV/view?usp=sharing
A minimal example showing FastAPI integration with MCP (Model Context Protocol) for Gemini CLI.

## Files

- `app.py` - Simple FastAPI app with `/hello` endpoint
- `mcp_server.py` - MCP server with `say_hello` tool
- `.gemini/settings.json` - Gemini CLI MCP configuration

## Setup

1. Install dependencies:
```bash
pip install fastapi uvicorn httpx mcp
```

2. Install Gemini CLI:
```bash
pip install google-generativeai
```

## Usage

### 1. Start FastAPI app
```bash
python app.py
```
App runs on http://localhost:8000

### 2. Start MCP server (in another terminal)
```bash
python mcp_server.py
```

### 3. Use Gemini CLI
```bash
gemini mcp list
```

### 4. Call the tool
```bash
gemini mcp call say_hello
```

## Test the FastAPI endpoint directly
```bash
curl http://localhost:8000/hello
```

## Expected Output

The `say_hello` tool should return:
```json
{
  "message": "Hello World"
}

```
