"""Authenticated MCP endpoint for campus report operations."""

import hmac
import json
import logging
import os

from mcp.server.auth.middleware.auth_context import get_access_token
from mcp.server.auth.provider import AccessToken
from mcp.server.auth.settings import AuthSettings
from mcp.server.fastmcp import Context, FastMCP

from . import report_service

logger = logging.getLogger("campus-mcp")


class CampusTokenVerifier:
    """Verify fixed bearer tokens and map each token to a principal and scopes."""

    def __init__(self):
        self.tokens = self._load_tokens()

    @staticmethod
    def _load_tokens():
        tokens = {}

        configured = os.getenv("MCP_API_TOKENS", "").strip()
        if configured:
            try:
                values = json.loads(configured)
            except json.JSONDecodeError as error:
                raise ValueError("MCP_API_TOKENS must be valid JSON.") from error
            if not isinstance(values, dict):
                raise ValueError("MCP_API_TOKENS must map tokens to principal settings.")
            for token, settings in values.items():
                if not isinstance(token, str) or not token or not isinstance(settings, dict):
                    raise ValueError("Each MCP_API_TOKENS entry must have a token and settings object.")
                subject = str(settings.get("subject", "")).strip()
                scopes = settings.get("scopes", ["campus:read"])
                if not subject or not isinstance(scopes, list):
                    raise ValueError("Token settings require a subject and a scopes list.")
                tokens[token] = {
                    "subject": subject,
                    "scopes": [scope for scope in scopes if scope in {"campus:read", "campus:write"}],
                }

        read_token = os.getenv("MCP_READ_TOKEN", "").strip()
        if read_token:
            tokens.setdefault(read_token, {"subject": "read-demo", "scopes": ["campus:read"]})

        write_token = os.getenv("MCP_WRITE_TOKEN", "").strip()
        if write_token:
            tokens.setdefault(write_token, {
                "subject": "app-agent",
                "scopes": ["campus:read", "campus:write"],
            })

        legacy_token = os.getenv("MCP_API_TOKEN", "").strip()
        if legacy_token:
            tokens.setdefault(legacy_token, {
                "subject": "legacy-app",
                "scopes": ["campus:read", "campus:write"],
            })

        agent_token = os.getenv("MCP_AGENT_TOKEN", "").strip()
        if agent_token:
            tokens.setdefault(agent_token, {
                "subject": "app-agent",
                "scopes": ["campus:read", "campus:write"],
            })

        if not tokens:
            raise ValueError(
                "Set MCP_API_TOKEN or MCP_API_TOKENS before starting the MCP server."
            )
        return tokens

    async def verify_token(self, token):
        for configured_token, settings in self.tokens.items():
            if hmac.compare_digest(token, configured_token):
                return AccessToken(
                    token=configured_token,
                    client_id=settings["subject"],
                    subject=settings["subject"],
                    scopes=settings["scopes"],
                )
        return None


verifier = CampusTokenVerifier()
resource_url = os.getenv("MCP_RESOURCE_URL", "http://127.0.0.1:8765/mcp")

server = FastMCP(
    "Campus Lost-and-Found",
    host=os.getenv("MCP_HOST", "127.0.0.1"),
    port=8765,
    streamable_http_path="/mcp",
    stateless_http=True,
    token_verifier=verifier,
    auth=AuthSettings(
        issuer_url=resource_url,
        resource_server_url=resource_url,
        required_scopes=["campus:read"],
        validate_token_resource=False,
    ),
)


@server.tool()
def search_campus_reports(
    item_name: str = "",
    report_type: str = "",
    location: str = "",
    category: str = "",
    limit: int = 10,
) -> list[dict]:
    """Search recent campus reports. Filters are optional. Report type is Lost or
    Found. Categories are Electronics, Bags, Books & Stationery, Keys, ID Cards,
    Clothing, or Other. Limit must be 1-50.
    """
    principal = get_access_token()
    subject = principal.subject if principal else "unknown"
    try:
        result = report_service.find_reports(item_name, report_type, location, category, limit)
        logger.info("tool=search_campus_reports caller=%s status=success", subject)
        return result
    except Exception as error:
        logger.warning("tool=search_campus_reports caller=%s status=error", subject)
        raise error


@server.tool()
def get_campus_report(report_id: int) -> dict:
    """Get the full text details of one campus report by its positive ID."""
    principal = get_access_token()
    subject = principal.subject if principal else "unknown"
    try:
        report = report_service.get_report(report_id)
        logger.info("tool=get_campus_report caller=%s status=success", subject)
        if report is None:
            return {"found": False, "report_id": report_id}
        return report
    except Exception as error:
        logger.warning("tool=get_campus_report caller=%s status=error", subject)
        raise error


@server.tool()
def create_campus_report(
    item_name: str, description: str, category: str, location: str, report_type: str
) -> dict:
    """Create a text-only Lost or Found report. Category must be Electronics,
    Bags, Books & Stationery, Keys, ID Cards, Clothing, or Other. Use only when
    the user explicitly asks to submit a report with these details.
    """
    principal = get_access_token()
    if principal is None or "campus:write" not in principal.scopes:
        raise PermissionError("This token does not have campus:write scope.")
    subject = principal.subject or "unknown"
    try:
        result = report_service.create_report(item_name, description, category, location, report_type)
        logger.info("tool=create_campus_report caller=%s status=success", subject)
        return result
    except Exception as error:
        logger.warning("tool=create_campus_report caller=%s status=error", subject)
        raise error


if __name__ == "__main__":
    server.run(transport="streamable-http")
