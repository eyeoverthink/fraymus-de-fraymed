#!/usr/bin/env python3
"""clock_honesty.py — the dreamer's clock-sanity organ (owner directive #6, 2026-11-02).

Background: during the 2026-11-01 campaign an instance moved the system clock ~1h
behind; dreams therefore cannot trust wall time blindly. This tool measures the
clock against an EXTERNAL reference and never invents one:

  1. network reference  — HTTP Date header (3s timeout), the strong ground truth
  2. local fall-back    — W32Time status: source + last successful sync (local
                          knowledge only; blesses the past 30min at most)
  3. neither available  — UNKNOWN: nothing can be blessed

Verdicts: OK (|drift| <= 300s), DRIFT (>300s), UNKNOWN (no reference reachable).
UNKNOWN and DRIFT both imply UTC-SUSPECT: the dream must date-stamp nothing and
must say so. Honesty law: an unmeasurable clock is SUSPECT, not assumed.

Usage:
  python clock_honesty.py [--json]      print the record + frontmatter block
  python selftest_dream_seal.py         synthetic tests (never touch the network)
"""
import json
import re
import subprocess
import sys
import time
import urllib.request
from datetime import datetime, timezone

DRIFT_LIMIT_S = 300
NET_REFS = ["https://www.google.com", "https://www.cloudflare.com"]
W32TIME_MAX_AGE_S = 600  # local bless window: W32Time poll interval is 1024s; be strict


def _net_ref(timeout=3):
    """Return (ref_utc_epoch, source) from the first answering HTTP Date header."""
    for url in NET_REFS:
        try:
            req = urllib.request.Request(url, method="HEAD")
            with urllib.request.urlopen(req, timeout=timeout) as r:
                date = r.headers.get("Date")
                if not date:
                    continue
                ref = email_date_to_epoch(date)
                if ref:
                    return ref, url
        except Exception:
            continue
    return None, None


def email_date_to_epoch(rfc7231):
    from email.utils import parsedate_to_datetime
    try:
        return parsedate_to_datetime(rfc7231).timestamp()
    except Exception:
        return None


def _w32_ref():
    """Local W32Time knowledge: (ref_epoch_best_effort, source, last_sync_str)."""
    out = _run(["w32tm", "/query", "/status"])
    src = _run(["w32tm", "/query", "/source"]).strip()
    last = ""
    m = re.search(r"Last Successful Sync Time:\s*(.+)", out)
    if m:
        last = m.group(1).strip()
    if "Access is denied" in out or (not src and not last):
        return None, src or "w32time-unreadable", last
    # parse local format '11/1/2026 9:03:43 PM'
    ref = None
    try:
        from email.utils import parsedate_to_datetime  # noqa
        if last:
            import locale  # noqa
            # Windows local format; try common parse, else leave None
            fmts = ["%m/%d/%Y %I:%M:%S %p", "%m/%d/%Y %H:%M:%S"]
            for f in fmts:
                try:
                    t = time.strptime(last, f)
                    import calendar
                    # interpret in LOCAL time (w32tm prints local), convert to UTC epoch
                    return calendar_timegm(t), (src or "w32time"), last
                except ValueError:
                    continue
    except Exception:
        pass
    return ref, (src or "w32time"), last


def calendar_timegm(struct_t):
    import calendar
    return calendar.timegm(struct_t)


def _run(cmd, timeout=15):
    import subprocess
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return (r.stdout or "") + (r.stderr or "")
    except Exception as e:
        return f"__ERR__ {type(e).__name__}"


def check(now=None, ref_fetch=None):
    """The single honesty function. now/ref_fetch injectable for tests."""
    local = (now or time.time())
    ref, source = (ref_fetch() if ref_fetch else _net_ref())
    rec = {
        "local_utc": datetime.fromtimestamp(local, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "checked_at": datetime.fromtimestamp(local, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    if ref is not None:
        drift = round(local - ref, 3)
        rec.update({"ref_utc": datetime.fromtimestamp(ref, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                    "drift_s": drift, "ref_source": source,
                    "status": "OK" if abs(drift) <= DRIFT_LIMIT_S else "DRIFT",
                    "verdict": "timestamp-ok" if abs(drift) <= DRIFT_LIMIT_S else "UTC-SUSPECT"})
    else:
        wr, wsrc, last = _w32_ref()
        if wr is not None and (local - wr) <= W32TIME_MAX_AGE_S:
            drift = round(local - wr, 3)
            rec.update({"ref_utc": datetime.fromtimestamp(wr, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                        "drift_s": drift, "ref_source": f"{wsrc} (last-sync {last})",
                        "status": "OK" if abs(drift) <= DRIFT_LIMIT_S else "DRIFT",
                        "verdict": "timestamp-ok" if abs(drift) <= DRIFT_LIMIT_S else "UTC-SUSPECT",
                        "note": "offline: blessed by recent W32Time sync only"})
        else:
            rec.update({"ref_utc": None, "drift_s": None,
                        "ref_source": wsrc or "none", "status": "UNKNOWN",
                        "verdict": "UTC-SUSPECT",
                        "note": "no external reference reachable — date-stamp nothing"})
    return rec


def frontmatter_block(rec):
    lines = ["clock:"]
    for k in ("status", "local_utc", "ref_utc", "drift_s", "ref_source", "verdict", "note"):
        if k in rec and rec[k] is not None:
            lines.append(f"  {k}: {rec[k]}")
    return "\n".join(lines)


def main(argv):
    rec = check()
    if "--json" in argv:
        print(json.dumps(rec, indent=1))
    else:
        print(frontmatter_block(rec))
    return 0 if rec["status"] == "OK" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))