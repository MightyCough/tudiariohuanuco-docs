"""apa7pub.gdocs_auth - optional Google OAuth for the gdocs target (stdlib only).

Secrets never live in apa7pub.json. Three modes (outputs.gdocs.auth.mode):
  oauth        (default) token file written by `apa7pub gdocs-login` (~/.apa7pub/gdocs_token.json, 0600)
  env          APA7PUB_GDOCS_ACCESS_TOKEN, or APA7PUB_GDOCS_CLIENT_ID/_CLIENT_SECRET/_REFRESH_TOKEN
  antigravity  read-only use of an existing Antigravity MCP token store (auth.tokenStorePath)
"""

from __future__ import annotations

import base64
import hashlib
import http.server
import json
import os
import secrets
import threading
import urllib.parse
import urllib.request
import webbrowser
from pathlib import Path
from typing import Any

SCOPES = "https://www.googleapis.com/auth/documents https://www.googleapis.com/auth/drive.file"
TOKEN_URL = "https://oauth2.googleapis.com/token"
AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
DEFAULT_TOKEN_FILE = "~/.apa7pub/gdocs_token.json"
DEFAULT_ANTIGRAVITY_ENDPOINT = "https://docsmcp.googleapis.com/mcp/v1"


def _refresh(client_id: str, client_secret: str, refresh_token: str, token_url: str = TOKEN_URL) -> str:
    data = urllib.parse.urlencode({
        "client_id": client_id, "client_secret": client_secret,
        "refresh_token": refresh_token, "grant_type": "refresh_token",
    }).encode()
    with urllib.request.urlopen(urllib.request.Request(token_url, data=data), timeout=30) as r:
        return json.loads(r.read().decode())["access_token"]


def get_access_token(auth: dict[str, Any], endpoint: str = DEFAULT_ANTIGRAVITY_ENDPOINT) -> str:
    mode = auth.get("mode", "oauth")
    if mode == "env":
        env = os.environ
        if env.get("APA7PUB_GDOCS_ACCESS_TOKEN"):
            return env["APA7PUB_GDOCS_ACCESS_TOKEN"]
        try:
            return _refresh(env["APA7PUB_GDOCS_CLIENT_ID"], env["APA7PUB_GDOCS_CLIENT_SECRET"], env["APA7PUB_GDOCS_REFRESH_TOKEN"])
        except KeyError as e:
            raise RuntimeError(f"Missing environment variable {e}. See README (Google Docs).") from e
    if mode == "oauth":
        path = Path(auth.get("tokenFile") or DEFAULT_TOKEN_FILE).expanduser()
        if not path.exists():
            raise RuntimeError(f"No Google token at {path}. Run: apa7pub gdocs-login --client-secret-file <client_secret.json>")
        t = json.loads(path.read_text(encoding="utf-8"))
        return _refresh(t["client_id"], t["client_secret"], t["refresh_token"])
    if mode == "antigravity":
        path = Path(auth.get("tokenStorePath", "")).expanduser()
        if not path.is_file():
            raise RuntimeError(f"Antigravity token store not found: {path}")
        entry = json.loads(path.read_text(encoding="utf-8"))[endpoint]
        tok = entry.get("token", {})
        if tok.get("refresh_token"):
            return _refresh(entry["client_id"], entry["client_secret"], tok["refresh_token"], entry.get("token_url", TOKEN_URL))
        return tok.get("access_token", "")
    raise ValueError(f"Unknown gdocs auth mode '{mode}' (oauth | env | antigravity)")


def login(client_secret_file: Path, token_file: str = DEFAULT_TOKEN_FILE) -> Path:
    """Browser loopback OAuth (PKCE) with the user's own Google Cloud 'Desktop app' client."""
    info = json.loads(Path(client_secret_file).read_text(encoding="utf-8"))
    info = info.get("installed") or info.get("web") or info
    verifier = secrets.token_urlsafe(64)
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
    state = secrets.token_urlsafe(16)
    box: dict[str, str] = {}
    done = threading.Event()

    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(self):  # noqa: N802
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            if q.get("state", [""])[0] == state and "code" in q:
                box["code"] = q["code"][0]
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"apa7pub: login complete. You can close this tab.")
            done.set()

        def log_message(self, *a):
            pass

    srv = http.server.HTTPServer(("127.0.0.1", 0), H)
    redirect = f"http://127.0.0.1:{srv.server_port}"
    url = AUTH_URL + "?" + urllib.parse.urlencode({
        "client_id": info["client_id"], "redirect_uri": redirect, "response_type": "code",
        "scope": SCOPES, "access_type": "offline", "prompt": "consent", "state": state,
        "code_challenge": challenge, "code_challenge_method": "S256",
    })
    print("Open this URL if the browser does not start:\n" + url)
    webbrowser.open(url)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    done.wait(timeout=300)
    srv.shutdown()
    if "code" not in box:
        raise RuntimeError("Login failed or timed out.")
    data = urllib.parse.urlencode({
        "client_id": info["client_id"], "client_secret": info.get("client_secret", ""),
        "code": box["code"], "code_verifier": verifier, "redirect_uri": redirect, "grant_type": "authorization_code",
    }).encode()
    with urllib.request.urlopen(urllib.request.Request(info.get("token_uri", TOKEN_URL), data=data), timeout=30) as r:
        res = json.loads(r.read().decode())
    if "refresh_token" not in res:
        raise RuntimeError("Google returned no refresh_token; revoke app access and retry.")
    out = Path(token_file).expanduser()
    out.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(out, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump({"client_id": info["client_id"], "client_secret": info.get("client_secret", ""), "refresh_token": res["refresh_token"]}, f)
    return out
