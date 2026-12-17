#!/usr/bin/env python3
"""
fraymus_runner.py — Zero-Config Unified Desktop & Edge Runner for Fraymus.

Boots the entire sovereign stack in a single command:
1. Recompiles Java Daemon bytecode (src/FraymusDreamer120BDaemon.java).
2. Spawns Java Daemon HTTP Gateway on port 8080.
3. Spawns Synapse Bus API Server on port 8888.
4. Verifies health probes on both ports.
5. Launches Fraymus_Ouroborus_120B_Portal_v3.html in the default browser.
6. Handles graceful shutdown on SIGINT/SIGTERM.
"""

import os
import sys
import time
import subprocess
import urllib.request
import urllib.error
import webbrowser
import signal

HOME = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def run_command(cmd, cwd=HOME, shell=False):
    print(f"[RUNNER] Executing: {' '.join(cmd) if isinstance(cmd, list) else cmd}")
    res = subprocess.run(cmd, cwd=cwd, shell=shell, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"[RUNNER ERROR] Command failed (exit {res.returncode}):\n{res.stderr}")
    return res

def wait_for_http(url, name, timeout_sec=20):
    start = time.time()
    while time.time() - start < timeout_sec:
        try:
            with urllib.request.urlopen(url, timeout=2) as resp:
                if resp.status in (200, 204):
                    print(f"[RUNNER] ✅ {name} online at {url}")
                    return True
        except Exception:
            time.sleep(0.5)
    print(f"[RUNNER WARNING] {name} did not respond within {timeout_sec}s")
    return False

def main():
    print("=" * 70)
    print("🧬 FRAYNIX-DREAMER 120B & UNSLOTH MIRROR — UNIFIED DESKTOP RUNNER")
    print("   Architect: Vaughn D. Scott / EYEOVERTHINK (US Reg #6098807)")
    print("=" * 70)

    # 1. Compile Java Daemon
    print("\n[STEP 1/4] Compiling Java Daemon Engine...")
    compile_res = run_command(["javac", "-cp", "src", "src/FraymusDreamer120BDaemon.java"])
    if compile_res.returncode != 0:
        print("[RUNNER FATAL] Java compilation failed. Please verify JDK 21+ is in PATH.")
        sys.exit(1)
    print("[RUNNER] ✅ Daemon bytecode compiled successfully.")

    procs = []

    def cleanup(sig=None, frame=None):
        print("\n[RUNNER] Shutting down Fraymus processes...")
        for p in procs:
            try:
                p.terminate()
                p.wait(timeout=3)
            except Exception:
                try:
                    p.kill()
                except Exception:
                    pass
        print("[RUNNER] All processes stopped. Sovereign session closed.")
        sys.exit(0)

    signal.signal(signal.SIGINT, cleanup)
    signal.signal(signal.SIGTERM, cleanup)

    # 2. Launch Java Daemon (:8080)
    print("\n[STEP 2/4] Spawning Java Daemon on port 8080...")
    daemon_proc = subprocess.Popen(
        ["java", "-cp", "src", "FraymusDreamer120BDaemon", "."],
        cwd=HOME,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    procs.append(daemon_proc)

    # 3. Launch Synapse Server (:8888)
    print("\n[STEP 3/4] Spawning Synapse Server on port 8888...")
    synapse_proc = subprocess.Popen(
        ["node", "server/core/synapse-server.js"],
        cwd=HOME,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    procs.append(synapse_proc)

    # Health Checks
    d_ok = wait_for_http("http://localhost:8080/api/status", "Java Daemon (:8080)")
    s_ok = wait_for_http("http://localhost:8888/v1/models", "Synapse Bus (:8888)")

    # 4. Open Portal
    print("\n[STEP 4/4] Opening Production Portal UI...")
    portal_path = os.path.join(HOME, "Fraymus_Ouroborus_120B_Portal_v3.html")
    if os.path.exists(portal_path):
        portal_url = f"file:///{portal_path.replace(os.sep, '/')}"
        webbrowser.open(portal_url)
        print(f"[RUNNER] ✅ Portal opened: {portal_url}")
    else:
        print("[RUNNER WARNING] Portal file not found.")

    print("\n" + "=" * 70)
    print("🚀 FRAYMUS 120B UNIFIED STACK IS LIVE!")
    print("   Daemon REST Gateway:   http://localhost:8080")
    print("   Synapse OpenAI API:    http://localhost:8888/v1")
    print("   REM Sleep Endpoint:    http://localhost:8080/api/rem/status")
    print("   Press Ctrl+C to terminate all services.")
    print("=" * 70 + "\n")

    try:
        while True:
            time.sleep(1)
            if daemon_proc.poll() is not None:
                print("[RUNNER ALERT] Daemon process exited unexpectedly.")
                break
            if synapse_proc.poll() is not None:
                print("[RUNNER ALERT] Synapse server exited unexpectedly.")
                break
    except KeyboardInterrupt:
        pass
    finally:
        cleanup()

if __name__ == "__main__":
    main()
