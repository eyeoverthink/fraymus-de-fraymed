"""Small, dependency-free REST provider adapters. Keys never enter browser UI."""
import json
import os
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

class ProviderError(Exception):
    pass

def post_json(url, payload, headers, timeout):
    data = json.dumps(payload).encode('utf-8')
    req = Request(url, data=data, method='POST', headers={'Content-Type':'application/json', **headers})
    try:
        with urlopen(req, timeout=timeout) as response:
            return json.load(response)
    except HTTPError as e:
        raise ProviderError(f'HTTP {e.code}: {e.read(500).decode("utf-8", "replace")}') from e
    except (URLError, TimeoutError) as e:
        raise ProviderError(str(e)) from e

def call_provider(slot, system, user, timeout=90, max_tokens=1500):
    kind = slot.get('kind','demo')
    if kind == 'demo':
        return demo_reply(slot, user)
    model = slot.get('model')
    if not model or model.startswith('YOUR_'):
        raise ProviderError(f'{slot.get("name")}: set a real model name in providers.json')
    key = os.environ.get(slot.get('key_env',''), '')
    if kind in ('openai','openai_compatible'):
        url = slot.get('url') or 'https://api.openai.com/v1/chat/completions'
        if not key and not url.startswith(('http://127.0.0.1:', 'http://localhost:')):
            raise ProviderError(f'{slot.get("name")}: missing API key')
        headers = {'Authorization':'Bearer '+key} if key else {}
        data = post_json(url, {'model':model,'messages':[{'role':'system','content':system},{'role':'user','content':user}], 'temperature':0.2,'max_tokens':max_tokens}, headers, timeout)
        return data['choices'][0]['message']['content'] or ''
    if kind == 'anthropic':
        if not key: raise ProviderError('Missing Anthropic API key')
        url = slot.get('url','https://api.anthropic.com/v1/messages')
        data = post_json(url, {'model':model,'max_tokens':max_tokens,'system':system,'messages':[{'role':'user','content':user}]}, {'x-api-key':key,'anthropic-version':'2023-06-01'}, timeout)
        return '\n'.join(x.get('text','') for x in data.get('content',[]) if x.get('type')=='text')
    if kind == 'gemini':
        if not key: raise ProviderError('Missing Gemini API key')
        url = slot.get('url') or f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent'
        data = post_json(url, {'systemInstruction':{'parts':[{'text':system}]},'contents':[{'role':'user','parts':[{'text':user}]}],'generationConfig':{'maxOutputTokens':max_tokens,'temperature':0.2}}, {'x-goog-api-key':key},timeout)
        return '\n'.join(p.get('text','') for c in data.get('candidates',[]) for p in c.get('content',{}).get('parts',[]) if 'text' in p)
    if kind == 'ollama':
        data = post_json(slot.get('url','http://127.0.0.1:11434/api/chat'),{'model':model,'stream':False,'messages':[{'role':'system','content':system},{'role':'user','content':user}],'options':{'temperature':0.2}}, {}, timeout)
        return data['message']['content']
    raise ProviderError(f'Unsupported kind: {kind}')

def demo_reply(slot, user):
    """Synthetic fixture, never described as a real model result."""
    import re
    match = re.search(r'STAGE_NUMBER:\s*(\d+)',user)
    stage = int(match.group(1)) if match else 1
    stage_type = ['architecture','interface','state','implementation','risks','tests','optimization','integration'][(stage-1)%8]
    updates = {
      'architecture': ('Represent the requested system as a versioned component graph.', 'Define graph nodes, edges and lifecycle events.'),
      'interface': ('Use typed input/output contracts and isolate adapters.', 'Define a JSON schema for every module boundary.'),
      'state': ('Persist states and transitions in an append-only event log.', 'Implement replay and snapshot behavior.'),
      'implementation': ('Build a minimal deterministic simulation before connecting models.', 'Create an executable state-transition loop.'),
      'risks': ('Unverified physics terminology must not be treated as experimentally demonstrated.', 'Mark untested mechanisms as hypotheses.'),
      'tests': ('Add invariants for identity, transitions, and replay.', 'Write a deterministic round-trip test.'),
      'optimization': ('Measure runtime and memory before choosing optimization.', 'Add a benchmark fixture.'),
      'integration': ('Expose a stable API and package the validated components.', 'Create a versioned manifest.')
    }
    logic, task = updates[stage_type]
    return json.dumps({'new_logic':[logic], 'improved_logic':[], 'contradictions':[], 'implementation_steps':[task], 'test_cases':[f'Check {stage_type} contract at stage {stage}'], 'unsupported_claims':(['Physical quantum implementation not established'] if stage_type=='risks' else []), 'remaining_dependencies':[], 'confidence':'unverified', 'notes':'Synthetic demonstration only'})
