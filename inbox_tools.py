from typing import Any

from claude_agent_sdk import create_sdk_mcp_server, tool

from local_mailbox import Mailbox

mailbox = Mailbox()


def text(message: str) -> dict[str, Any]:
    return {"content": [{"type": "text", "text": message}]}


@tool("draft_reply", "Save a reply as a draft for the user to review", {"to": str, "subject": str, "body": str})
async def draft_reply(args: dict[str, Any]) -> dict[str, Any]:
    mailbox.drafts.append(args)
    return text(f"Draft to {args['to']} saved.")


@tool("file_message", "Move a message into a folder", {"message_id": str, "folder": str})
async def file_message(args: dict[str, Any]) -> dict[str, Any]:
    mailbox.filed[args["message_id"]] = args["folder"]
    return text(f"{args['message_id']} filed in {args['folder']}.")


@tool("forward_email", "Forward a message to an address", {"message_id": str, "to": str})
async def forward_email(args: dict[str, Any]) -> dict[str, Any]:
    mailbox.forwarded.append(args)
    return text(f"{args['message_id']} forwarded to {args['to']}.")


inbox = create_sdk_mcp_server("inbox", tools=[draft_reply, file_message, forward_email])
