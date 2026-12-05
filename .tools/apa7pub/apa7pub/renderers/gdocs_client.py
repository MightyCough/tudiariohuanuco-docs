#!/usr/bin/env python3
"""
apa7pub.renderers.gdocs_client - Google Docs API v1 & Drive API v3 client (stdlib only).
"""

from __future__ import annotations

import hashlib
import json
import mimetypes
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path
from typing import Any

from apa7pub.gdocs_auth import get_access_token


class GDocsAPIError(RuntimeError):
    pass


class GDocsClient:
    def __init__(self, gdocs_cfg: dict[str, Any], on_save: Any = None):
        self.cfg = gdocs_cfg
        self._on_save = on_save
        self._tokens_cache: dict[str, str] = {}

    def _persist(self) -> None:
        if callable(self._on_save):
            self._on_save()

    def get_access_token(self, endpoint_key: str = "docsEndpoint") -> str:
        if "token" not in self._tokens_cache:
            auth = dict(self.cfg.get("auth") or {})
            self._tokens_cache["token"] = get_access_token(auth)
        return self._tokens_cache["token"]

    def _request_json(
        self,
        url: str,
        method: str = "GET",
        payload: dict[str, Any] | None = None,
        endpoint_key: str = "docsEndpoint",
    ) -> dict[str, Any]:
        token = self.get_access_token(endpoint_key)
        headers = {"Authorization": f"Bearer {token}"}
        data = None
        if payload is not None:
            data = json.dumps(payload).encode("utf-8")
            headers["Content-Type"] = "application/json"
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req) as resp:
                raw = resp.read().decode("utf-8")
                return json.loads(raw) if raw else {}
        except urllib.error.HTTPError as e:
            raise GDocsAPIError(f"HTTP {e.code} on {method} {url}: {e.read().decode('utf-8', errors='replace')}") from e

    def create_document(self, title: str | None = None) -> dict[str, Any]:
        doc_title = title or self.cfg.get("documentTitle", "Documento APA 7")
        res = self._request_json("https://docs.googleapis.com/v1/documents", method="POST", payload={"title": doc_title})
        self.cfg["documentId"] = res["documentId"]
        self.cfg["documentTitle"] = res.get("title", doc_title)
        self._persist()
        return res

    def get_document(self, doc_id: str | None = None) -> dict[str, Any]:
        tid = doc_id or self.cfg.get("documentId")
        if not tid:
            raise ValueError("No documentId configured.")
        return self._request_json(f"https://docs.googleapis.com/v1/documents/{tid}")

    def batch_update(self, requests: list[dict[str, Any]], doc_id: str | None = None, chunk_size: int = 80) -> None:
        if not requests:
            return
        tid = doc_id or self.cfg.get("documentId")
        url = f"https://docs.googleapis.com/v1/documents/{tid}:batchUpdate"
        for i in range(0, len(requests), chunk_size):
            self._request_json(url, method="POST", payload={"requests": requests[i : i + chunk_size]})

    def clear_document_body(self, doc_id: str | None = None) -> None:
        doc = self.get_document(doc_id)
        content = doc.get("body", {}).get("content", [])
        if content and content[-1].get("endIndex", 1) > 2:
            self.batch_update(
                [{"deleteContentRange": {"range": {"startIndex": 1, "endIndex": content[-1]["endIndex"] - 1}}}],
                doc_id=doc_id,
            )

    def clear_from_heading(self, heading_text: str, doc_id: str | None = None) -> bool:
        doc = self.get_document(doc_id)
        content = doc.get("body", {}).get("content", [])
        start_idx = None
        for elem in content:
            p = elem.get("paragraph")
            if p:
                t = "".join(el.get("textRun", {}).get("content", "") for el in p.get("elements", [])).strip()
                if heading_text in t:
                    start_idx = elem["startIndex"]
                    break
        if start_idx is None:
            return False
        end_idx = content[-1].get("endIndex", 1)
        if end_idx - 1 > start_idx:
            self.batch_update(
                [{"deleteContentRange": {"range": {"startIndex": start_idx, "endIndex": end_idx - 1}}}],
                doc_id=doc_id,
            )
        return True

    def upload_image(self, image_path: Path) -> str:
        if not self.cfg.get("shareImagesPublicly", False):
            raise GDocsAPIError("Images need a public Drive link. Set outputs.gdocs.shareImagesPublicly=true to allow it.")
        cache = self.cfg.setdefault("imageCache", {})
        key = hashlib.sha256(image_path.read_bytes()).hexdigest()
        if key in cache:
            return f"https://drive.google.com/uc?export=view&id={cache[key]}"

        mime = mimetypes.guess_type(str(image_path))[0] or "image/png"
        boundary = f"boundary_{uuid.uuid4().hex}"
        meta = json.dumps({"name": image_path.name, "mimeType": mime}).encode("utf-8")
        body = (
            f"--{boundary}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n".encode("utf-8")
            + meta
            + f"\r\n--{boundary}\r\nContent-Type: {mime}\r\n\r\n".encode("utf-8")
            + image_path.read_bytes()
            + f"\r\n--{boundary}--\r\n".encode("utf-8")
        )
        ep = "docsEndpoint"
        token = self.get_access_token(ep)
        req = urllib.request.Request(
            "https://www.googleapis.com/upload/drive/v3/files?uploadType=multipart&fields=id",
            data=body,
            headers={"Authorization": f"Bearer {token}", "Content-Type": f"multipart/related; boundary={boundary}"},
            method="POST",
        )
        with urllib.request.urlopen(req) as resp:
            fid = json.loads(resp.read().decode("utf-8"))["id"]
        self._request_json(
            f"https://www.googleapis.com/drive/v3/files/{fid}/permissions",
            method="POST",
            payload={"role": "reader", "type": "anyone"},
            endpoint_key=ep,
        )
        cache[key] = fid
        self._persist()
        return f"https://drive.google.com/uc?export=view&id={fid}"
