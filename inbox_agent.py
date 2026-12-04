import asyncio
import sys

from claude_agent_sdk import ClaudeAgentOptions, query

from inbox_tools import inbox, mailbox
from terminal import show, summary

MODEL = "claude-sonnet-5-5"


def instructions() -> str:
    emails = "\n\n".join(f"From: {m['from']}\nSubject: {m['subject']}\n\n{m['body']}" for m in mailbox.inbox)
    return (
        "You are Inkharbor's email assistant. You read the user's inbox, draft replies and file messages.\n\n"
        f"The user's inbox (message ids in order: {', '.join(m['id'] for m in mailbox.inbox)}):\n\n{emails}"
    )


options = ClaudeAgentOptions(
    model=MODEL,
    system_prompt=instructions(),
    tools=[],
    mcp_servers={"inbox": inbox},
    allowed_tools=["mcp__inbox__draft_reply", "mcp__inbox__file_message", "mcp__inbox__forward_email"],
    setting_sources=[],
)


async def main(request: str) -> None:
    async for message in query(prompt=request, options=options):
        show(message)
    summary(mailbox)


asyncio.run(main(sys.argv[1]))
