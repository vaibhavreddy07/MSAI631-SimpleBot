from aiohttp import web
from aiohttp.web import Request, Response
from botbuilder.core import BotFrameworkAdapter, BotFrameworkAdapterSettings, TurnContext
from botbuilder.schema import Activity
from bot import SimpleBot

SETTINGS = BotFrameworkAdapterSettings(app_id="", app_password="")
ADAPTER = BotFrameworkAdapter(SETTINGS)
BOT = SimpleBot()

async def messages(req: Request) -> Response:
    if req.content_type != "application/json":
        return Response(status=415)
    body = await req.json()
    activity = Activity().deserialize(body)
    auth_header = req.headers.get("Authorization", "")

    async def call_bot(turn_context: TurnContext):
        await BOT.on_turn(turn_context)

    await ADAPTER.process_activity(activity, auth_header, call_bot)
    return Response(status=200)

APP = web.Application()
APP.router.add_post("/api/messages", messages)

if __name__ == "__main__":
    print("Bot is running on http://localhost:3978/api/messages")
    web.run_app(APP, host="localhost", port=3978)