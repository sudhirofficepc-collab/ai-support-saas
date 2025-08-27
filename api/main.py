from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse, FileResponse, HTMLResponse
import os

app = FastAPI(title="AI Support SaaS - API (dev)")

@app.get('/health')
async def health():
    return {'status': 'ok'}

@app.post('/auth/register')
async def register(payload: dict):
    # Dev placeholder - persist to DB in full implementation
    return {'status': 'ok', 'message': 'register endpoint (dev placeholder)'}

@app.post('/chat')
async def chat(payload: dict):
    message = payload.get('message') if isinstance(payload, dict) else None
    if not message:
        raise HTTPException(status_code=400, detail='message required')
    # Simple dev echo + fake citation
    answer = f"DEV ECHO: {message}"
    return {'conversation_id': 'dev-1', 'answer': answer, 'citations': [{'title': 'Dev doc', 'uri': 'https://example.com'}], 'confidence': 0.5}

# Serve widget.js for dev demo
@app.get('/widget.js')
async def widget_js():
    path = os.path.join(os.path.dirname(__file__), 'widget.js')
    return FileResponse(path, media_type='application/javascript')

# Minimal widget frame (iframe) for demo
@app.get('/widget/frame')
async def widget_frame():
    html = """<!doctype html><html><body style='font-family:Arial;padding:12px;'><h3>Widget (Dev)</h3><div id='chat'>This is a dev widget. Try POST /api/chat</div></body></html>"""
    return HTMLResponse(content=html)
