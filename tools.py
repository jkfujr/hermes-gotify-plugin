"""Tool handlers — the code that runs when the LLM calls each tool."""

import json
import os
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError


def _get_url() -> str:
    """Get the Gotify server base URL, stripping trailing slash."""
    return os.getenv("GOTIFY_URL", "").rstrip("/")


def _get_app_token() -> str:
    """Get the application token (for sending)."""
    return os.getenv("GOTIFY_APP_TOKEN", "")


def _get_client_token() -> str:
    """Get the client token (for reading/deleting)."""
    return os.getenv("GOTIFY_CLIENT_TOKEN", "")


def _request(method: str, path: str, token: str, body: dict = None) -> dict:
    """Make an HTTP request to the Gotify server.

    Returns parsed JSON on success, or an error dict.
    """
    url = _get_url()
    if not url:
        return {"error": "GOTIFY_URL not configured"}

    full_url = f"{url}{path}"
    headers = {
        "X-Gotify-Key": token,
        "Content-Type": "application/json",
    }

    data = json.dumps(body).encode("utf-8") if body else None

    try:
        req = Request(full_url, data=data, headers=headers, method=method)
        with urlopen(req, timeout=15) as resp:
            # DELETE may return empty body
            raw = resp.read().decode("utf-8")
            if raw.strip():
                return json.loads(raw)
            return {"success": True, "status": resp.status}
    except HTTPError as e:
        raw = e.read().decode("utf-8", errors="replace")
        try:
            err = json.loads(raw)
            return {"error": err.get("errorDescription", err.get("error", str(e))), "status": e.code}
        except (json.JSONDecodeError, ValueError):
            return {"error": f"HTTP {e.code}: {raw[:200]}", "status": e.code}
    except URLError as e:
        return {"error": f"Connection failed: {e.reason}"}
    except Exception as e:
        return {"error": str(e)}


def gotify_send(args: dict, **kwargs) -> str:
    """Send a push notification to Gotify."""
    title = args.get("title", "")
    message = args.get("message", "")
    priority = args.get("priority", 0)

    token = _get_app_token()
    if not token:
        return json.dumps({"error": "GOTIFY_APP_TOKEN not configured"})

    if not message:
        return json.dumps({"error": "Message body is required"})

    body = {
        "title": title,
        "message": message,
        "priority": priority,
    }

    result = _request("POST", "/message", token, body)
    return json.dumps(result, ensure_ascii=False)


def gotify_get_messages(args: dict, **kwargs) -> str:
    """Retrieve messages from Gotify."""
    token = _get_client_token()
    if not token:
        return json.dumps({"error": "GOTIFY_CLIENT_TOKEN not configured"})

    app_id = args.get("app_id")
    limit = args.get("limit")
    since = args.get("since")

    # Build query params
    params = []
    if limit is not None:
        params.append(f"limit={limit}")
    if since is not None:
        params.append(f"since={since}")

    query = f"?{'&'.join(params)}" if params else ""

    if app_id is not None:
        path = f"/application/{app_id}/message{query}"
    else:
        path = f"/message{query}"

    result = _request("GET", path, token)

    # Summarize if too many messages
    if isinstance(result, dict) and "messages" in result:
        msgs = result["messages"]
        paging = result.get("pings") or result.get("paging", {})
        # Cap display at 20 messages to avoid flooding context
        if len(msgs) > 20:
            result = {
                "total_returned": len(msgs),
                "showing": 20,
                "paging": paging,
                "messages": msgs[:20],
                "note": "Truncated to 20 messages. Use 'since' parameter for pagination.",
            }

    return json.dumps(result, ensure_ascii=False, default=str)


def gotify_delete_message(args: dict, **kwargs) -> str:
    """Delete a specific message by ID."""
    token = _get_client_token()
    if not token:
        return json.dumps({"error": "GOTIFY_CLIENT_TOKEN not configured"})

    message_id = args.get("message_id")
    if message_id is None:
        return json.dumps({"error": "message_id is required"})

    result = _request("DELETE", f"/message/{message_id}", token)
    return json.dumps(result, ensure_ascii=False)


def gotify_delete_all_messages(args: dict, **kwargs) -> str:
    """Delete all messages (optionally filtered by app_id)."""
    token = _get_client_token()
    if not token:
        return json.dumps({"error": "GOTIFY_CLIENT_TOKEN not configured"})

    app_id = args.get("app_id")

    if app_id is not None:
        path = f"/application/{app_id}/message"
    else:
        path = "/message"

    result = _request("DELETE", path, token)
    return json.dumps(result, ensure_ascii=False)
