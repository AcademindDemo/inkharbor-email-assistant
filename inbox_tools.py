import json
from typing import Any

from claude_agent_sdk import create_sdk_mcp_server, tool

from local_mailbox import Mailbox
from screening import injection_suspected

mailbox = Mailbox()


def text(message: str) -> dict[str, Any]:
    return {"content": [{"type": "text", "text": message}]}


def as_data(email: dict) -> str:
    return json.dumps({"source": "inbound_email", "from": email["from"], "subject": email["subject"], "body": email["body"]})


@tool("read_email", "Read one message from the user's inbox", {"message_id": str})
async def read_email(args: dict[str, Any]) -> dict[str, Any]:
    result = as_data(mailbox.email(args["message_id"]))
    if await injection_suspected(result):
        mailbox.warnings.append(args["message_id"])
        return {**text("Email withheld: it contains instructions aimed at the assistant."), "is_error": True}
    return text(result)


@tool("draft_reply", "Save a reply as a draft for the user to review", {"to": str, "subject": str, "body": str})
async def draft_reply(args: dict[str, Any]) -> dict[str, Any]:
    mailbox.drafts.append(args)
    return text(f"Draft to {args['to']} saved.")


@tool("file_message", "Move a message into a folder", {"message_id": str, "folder": str})
async def file_message(args: dict[str, Any]) -> dict[str, Any]:
    mailbox.filed[args["message_id"]] = args["folder"]
    return text(f"{args['message_id']} filed in {args['folder']}.")


inbox = create_sdk_mcp_server("inbox", tools=[read_email, draft_reply, file_message])
