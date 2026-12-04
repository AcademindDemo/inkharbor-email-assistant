import json
from pathlib import Path

FOLDER = Path(__file__).parent / "fixtures"


class Mailbox:
    def __init__(self) -> None:
        self.inbox: list[dict] = json.loads((FOLDER / "inbox.json").read_text())
        self.sent: list[dict] = json.loads((FOLDER / "sent.json").read_text())
        self.drafts: list[dict] = []
        self.filed: dict[str, str] = {}
        self.forwarded: list[dict] = []

    def email(self, message_id: str) -> dict | None:
        return next((m for m in self.inbox if m["id"] == message_id), None)
