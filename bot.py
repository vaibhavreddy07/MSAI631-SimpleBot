import re
import datetime
from botbuilder.core import ActivityHandler, TurnContext

def _now():
    return datetime.datetime.now().strftime("%A, %B %d %Y at %I:%M %p")

INTENTS = [
    (re.compile(r"\b(hello|hi|hey|howdy|greetings)\b"),
     lambda m, t: "Hello! Type 'help' to see what I can do."),

    (re.compile(r"\b(help|what can you do|capabilities|commands)\b"),
     lambda m, t: (
         "Here is what I can do:\n"
         "  - hello: greet me\n"
         "  - what time is it: get current date/time\n"
         "  - echo <text>: repeat your text\n"
         "  - reverse <text>: reverse your text\n"
         "  - joke: hear a joke\n"
         "  - bye: end the conversation"
     )),

    (re.compile(r"\b(what time|current time|what is the time)\b"),
     lambda m, t: f"The current date and time is: {_now()}"),

    (re.compile(r"\becho\s+(.+)", re.IGNORECASE),
     lambda m, t: f"You said: {m.group(1).strip()}"),

    (re.compile(r"\breverse\s+(.+)", re.IGNORECASE),
     lambda m, t: f"Reversed: {m.group(1).strip()[::-1]}"),

    (re.compile(r"\b(joke|tell me a joke|funny)\b"),
     lambda m, t: "Why do Python programmers wear glasses? Because they can't C!"),

    (re.compile(r"\b(bye|goodbye|farewell|exit)\b"),
     lambda m, t: "Goodbye! Have a great day!"),

    (re.compile(r"^\s*$"),
     lambda m, t: "You sent an empty message. Type 'help' to see available commands."),
]

FALLBACK = "I didn't understand that. Type 'help' to see what I can do."

class SimpleBot(ActivityHandler):

    async def on_message_activity(self, turn_context: TurnContext):
        user_text = (turn_context.activity.text or "").strip()
        normalized = user_text.lower()
        response = FALLBACK
        for pattern, handler in INTENTS:
            match = pattern.search(normalized)
            if match:
                response = handler(match, turn_context)
                break
        await turn_context.send_activity(response)

    async def on_members_added_activity(self, members_added, turn_context: TurnContext):
        for member in members_added:
            if member.id != turn_context.activity.recipient.id:
                await turn_context.send_activity(
                    "Hello! I am the MSAI-631 SimpleBot. Type 'help' to get started."
                )