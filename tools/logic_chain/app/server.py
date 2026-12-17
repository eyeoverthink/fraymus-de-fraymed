"""Local HTTP dashboard and JSON API. No dependencies. Bind to loopback only."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse
from pathlib import Path
import json, os, threading, re
from .engine import ROOT, execute, export_skill

PORT=int(os.environ.get('FRAYMUS_PORT','8765'))
ACTIVE={}
LOCK=threading.Lock()

def read_config():
    return json.loads((ROOT/'config'/'providers.json').read_text(encoding='utf-8'))

def read_run(rid):
    if not re.fullmatch(r'[a-f0-9]{16}',rid): return None
    path=ROOT/'runs'/f'{rid}.json'
    return json.loads(path.read_text(encoding='utf-8')) if path.exists() else None

class Handler(BaseHTTPRequestHandler):
    def respond(self, obj, status=200):
        blob=json.dumps(obj,ensure_ascii=False).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type','application/json; charset=utf-8')
        self.send_header('Content-Length',str(len(blob)))
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Content-Type-Options','nosniff')
        self.end_headers();self.wfile.write(blob)

    def authorized(self):
        token=os.getenv('FRAYMUS_SERVER_TOKEN')
        return not token or self.headers.get('Authorization','') == 'Bearer '+token

    def do_GET(self):
        p=urlparse(self.path).path
        if p=='/':
            html=(ROOT/'app'/'index.html').read_bytes()
            self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self'; style-src 'self'; connect-src 'self'; base-uri 'none'; object-src 'none'");self.send_header('Content-Length',str(len(html)));self.end_headers();self.wfile.write(html);return
        if p in ('/app.js','/style.css'):
            path=ROOT/'app'/p[1:]
            data=path.read_bytes(); self.send_response(200);self.send_header('Content-Type','application/javascript' if p.endswith('.js') else 'text/css');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data);return
        if not self.authorized(): return self.respond({'error':'Unauthorized'},401)
        if p=='/api/config':
            config=read_config();config['slots']=[{k:v for k,v in s.items() if k!='key_env'} for s in config['slots']]
            return self.respond(config)
        if p=='/api/runs':
            result=[]
            for f in sorted((ROOT/'runs').glob('*.json'),reverse=True)[:100]:
                try:
                    r=json.loads(f.read_text());result.append({'id':r['id'],'request':r['request'][:180], 'status':r['status'],'created_at':r['created_at'],'stages':len(r['stages'])})
                except (ValueError, KeyError): pass
            return self.respond(result)
        if p.startswith('/api/runs/'):
            r=read_run(p.split('/')[-1]); return self.respond(r) if r else self.respond({'error':'Not found'},404)
        return self.respond({'error':'Not found'},404)

    def do_POST(self):
        if not self.authorized(): return self.respond({'error':'Unauthorized'},401)
        p=urlparse(self.path).path
        try:
            size=int(self.headers.get('Content-Length','0'))
            if size<=0 or size>20000: return self.respond({'error':'Invalid content length'},400)
            body=json.loads(self.rfile.read(size))
            if p=='/api/run':
                with LOCK:
                    if ACTIVE.get('busy'): return self.respond({'error':'Another chain is running'},409)
                    ACTIVE['busy']=True
                try:
                    config=read_config()
                    # Consent gate: remote providers require config opt-in and explicit request confirmation.
                    remote=any(s.get('kind') in ('openai','anthropic','gemini') or (s.get('kind')=='openai_compatible' and not s.get('url','').startswith(('http://127.0.0.1:','http://localhost:'))) for s in config['slots'])
                    if remote and not (config.get('allow_remote') and body.get('approve_remote') is True):
                        return self.respond({'error':'Remote providers require allow_remote=true in config AND approve_remote=true on this run'},403)
                    run=execute(body.get('request',''),config)
                    return self.respond(run)
                finally:
                    with LOCK: ACTIVE['busy']=False
            if p.startswith('/api/export/'):
                run=read_run(p.split('/')[-1])
                if not run:return self.respond({'error':'Run not found'},404)
                return self.respond(export_skill(run))
            return self.respond({'error':'Not found'},404)
        except (ValueError,KeyError,TypeError) as e:
            return self.respond({'error':str(e)},400)
        except Exception as e:
            return self.respond({'error':f'{type(e).__name__}: {e}'},500)

def main():
    print(f'FRAYMUS Logic Chain: http://127.0.0.1:{PORT}', flush=True)
    ThreadingHTTPServer(('127.0.0.1',PORT), Handler).serve_forever()

if __name__=='__main__': main()
