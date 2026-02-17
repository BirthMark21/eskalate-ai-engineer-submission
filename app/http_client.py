from __future__ import annotations

from typing import Any, Dict, Optional, Union

import logging
import requests

from .tokens import OAuth2Token

logger = logging.getLogger(__name__)


class Client:
    def __init__(self) -> None:
        self.oauth2_token: Union[OAuth2Token, Dict[str, Any], None] = None
        self.session = requests.Session()

    def refresh_oauth2(self) -> None:
        logger.info("Refreshing OAuth2 token")
        self.oauth2_token = OAuth2Token(access_token="fresh-token", expires_at=10**10)

    def request(
        self,
        method: str,
        path: str,
        *,
        api: bool = False,
        headers: Optional[Dict[str, str]] = None,
    ) -> Dict[str, Any]:
        # Create a copy to avoid mutating the user's input dictionary
        headers = headers.copy() if headers is not None else {}

        if api:
            if not isinstance(self.oauth2_token, OAuth2Token) or self.oauth2_token.expired:
                self.refresh_oauth2()

            if isinstance(self.oauth2_token, OAuth2Token):
                headers["Authorization"] = self.oauth2_token.as_header()

        # Ensure the path starts with a slash for safe concatenation
        safe_path = path if path.startswith("/") else f"/{path}"
        logger.debug("Requesting %s %s", method, safe_path)
        req = requests.Request(method=method, url=f"https://example.com{safe_path}", headers=headers)
        prepared = self.session.prepare_request(req)

        return {
            "method": method,
            "path": path,
            "headers": dict(prepared.headers),
        }