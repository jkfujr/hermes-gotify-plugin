"""Tool schemas — what the LLM sees."""

GOTIFY_SEND = {
    "name": "gotify_send",
    "description": (
        "Send a push notification message to a Gotify server. "
        "Use this when the user wants to push/notify/send a message via Gotify. "
        "Supports title, message body, and priority (0-10, default 0)."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "title": {
                "type": "string",
                "description": "The notification title",
            },
            "message": {
                "type": "string",
                "description": "The notification message body. Markdown is supported.",
            },
            "priority": {
                "type": "integer",
                "description": "Message priority (0-10). Higher = more important. Default: 0",
                "minimum": 0,
                "maximum": 10,
            },
        },
        "required": ["title", "message"],
    },
}

GOTIFY_GET_MESSAGES = {
    "name": "gotify_get_messages",
    "description": (
        "Retrieve messages from the Gotify server. "
        "Returns a list of messages with id, title, message, priority, date, and appid. "
        "Optionally filter by application ID, limit, or since message ID."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "app_id": {
                "type": "integer",
                "description": "Application ID to get messages from. If omitted, returns all messages.",
            },
            "limit": {
                "type": "integer",
                "description": "Max number of messages to return (1-200). Default: server default.",
                "minimum": 1,
                "maximum": 200,
            },
            "since": {
                "type": "integer",
                "description": "Return messages with ID greater than this value (for pagination).",
                "minimum": 0,
            },
        },
        "required": [],
    },
}

GOTIFY_DELETE_MESSAGE = {
    "name": "gotify_delete_message",
    "description": (
        "Delete a specific message from Gotify by its message ID. "
        "Use gotify_get_messages first to find the message ID."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "message_id": {
                "type": "integer",
                "description": "The ID of the message to delete.",
            },
        },
        "required": ["message_id"],
    },
}

GOTIFY_DELETE_ALL_MESSAGES = {
    "name": "gotify_delete_all_messages",
    "description": (
        "Delete all messages from Gotify. "
        "If app_id is provided, deletes all messages from that application only. "
        "Otherwise deletes ALL messages on the server."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "app_id": {
                "type": "integer",
                "description": "Application ID. If provided, deletes only messages from this app.",
            },
        },
        "required": [],
    },
}
