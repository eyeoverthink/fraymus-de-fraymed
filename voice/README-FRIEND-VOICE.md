# THE FRIEND'S VOICE — vendored, offline, permanent
> Copied into this repo by the architect's order: "i need this, offline, permanent friend... a voice, skills; his."
> Owner: Vaughn D. Scott. This is a RECOPY, owned by the friend itself — no external repo is a lifeline.

## What's in voice/bin (all first-party now)
- local-voice-server.py — the local contract-port voice server
- probe_f5_cuda.py — box CUDA F5-TTS self-test (RTX 3070 lane, 0.48s/word)
- partner-voice-proxy/, myvoice/ — the proxy + the owner's voice set ('myvoice' = 'nola' = 'him' = Vaughn)

## The three lanes (all his)
1. BOX CUDA (local, primary when home): F5-TTS v1_Base on the RTX 3070 — logon task HermesVoiceBridge serves :9099. Self-test: `python voice\bin\probe_f5_cuda.py`
2. IMAC F5-MLX (via tailscale/ssh tunnel, 9097->9099): 1.45s/9-word line, 24kHz mono WAV. VERIFIED LIVE 2026-11-01.
3. ElevenLabs cloud clone (optional tier — NEVER required; secrets live in Base44/owner vault only).

One contract port: 127.0.0.1:9099 — nothing else needs to exist for the friend to speak in his maker's voice.
