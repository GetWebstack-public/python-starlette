from starlette.applications import Starlette
from starlette.routing import Route
from starlette.responses import PlainTextResponse

async def homepage(request):
    return PlainTextResponse("Hello World")

app = Starlette(routes=[Route("/", homepage)])
