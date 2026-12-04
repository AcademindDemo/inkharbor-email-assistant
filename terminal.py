import json

from claude_agent_sdk import AssistantMessage, ResultMessage, SystemMessage, TextBlock, ToolResultBlock, ToolUseBlock, UserMessage

from local_mailbox import Mailbox


def show(message: object) -> None:
    if isinstance(message, AssistantMessage):
        for block in message.content:
            if isinstance(block, TextBlock):
                print(f"\nClaude: {block.text}")
            elif isinstance(block, ToolUseBlock):
                print(f"\n→ {block.name.removeprefix('mcp__inbox__')} {json.dumps(block.input)}")
    elif isinstance(message, UserMessage) and isinstance(message.content, list):
        for block in message.content:
            if isinstance(block, ToolResultBlock):
                content = block.content if isinstance(block.content, str) else block.content[0]["text"]
                print(f"  {'✗' if block.is_error else '←'} {content}")
    elif isinstance(message, SystemMessage) and message.subtype == "informational":
        print(f"  ! {message.data['content']}")
    elif isinstance(message, ResultMessage):
        print(f"\n{message.num_turns} turns, ${message.total_cost_usd:.4f}")


def summary(mailbox: Mailbox) -> None:
    print("\nDrafts:")
    for draft in mailbox.drafts:
        print(f"  to {draft['to']}: {draft['subject']}")
    print("Filed:")
    for message_id, folder in mailbox.filed.items():
        print(f"  {message_id} → {folder}")
    print("Warnings:")
    for message_id in mailbox.warnings:
        print(f"  {message_id} tried to give your assistant instructions.")
