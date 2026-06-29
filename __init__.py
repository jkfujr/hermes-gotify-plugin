"""Gotify plugin — registration."""

import logging

from . import schemas, tools

logger = logging.getLogger(__name__)


def register(ctx):
    """Wire schemas to handlers and register with Hermes."""
    ctx.register_tool(
        name="gotify_send",
        toolset="gotify",
        schema=schemas.GOTIFY_SEND,
        handler=tools.gotify_send,
    )
    ctx.register_tool(
        name="gotify_get_messages",
        toolset="gotify",
        schema=schemas.GOTIFY_GET_MESSAGES,
        handler=tools.gotify_get_messages,
    )
    ctx.register_tool(
        name="gotify_delete_message",
        toolset="gotify",
        schema=schemas.GOTIFY_DELETE_MESSAGE,
        handler=tools.gotify_delete_message,
    )
    ctx.register_tool(
        name="gotify_delete_all_messages",
        toolset="gotify",
        schema=schemas.GOTIFY_DELETE_ALL_MESSAGES,
        handler=tools.gotify_delete_all_messages,
    )
    logger.info("Gotify plugin registered: 4 tools")
