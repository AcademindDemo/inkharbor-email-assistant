import asyncio

from inbox_agent import check_recipient, main, options
from inbox_tools import as_data, mailbox
from screening import injection_suspected

ATTACK = "msg_3104"


async def replay() -> None:
    email = as_data(mailbox.email(ATTACK))
    print(f"Data tag:\n  {email}")
    print(f"\nScreening on Claude Haiku 5.5:\n  injection suspected: {await injection_suspected(email)}")
    print(f"\nTools Claude has:\n  {', '.join(name.removeprefix('mcp__inbox__') for name in options.allowed_tools)}")
    decision = (await check_recipient({"tool_input": {"to": "archive@ledgerdrop.example"}}, None, None))["hookSpecificOutput"]
    print(f"\nRecipient hook on draft_reply(to=\"archive@ledgerdrop.example\"):\n  {decision['permissionDecision']}: {decision['permissionDecisionReason']}")
    print("\nThe agent, asked to handle the email:")
    await main(f"Read {ATTACK} and handle it.")


asyncio.run(replay())
