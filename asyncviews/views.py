import asyncio
import httpx
from django.http import JsonResponse

async def async_view(req):
    for num in range(1, 6):
        await asyncio.sleep(1)
        print(num)

    async with httpx.AsyncClient() as client:
        r = await client.get("https://httpbin.org/")
        print(r)

    return JsonResponse({"message": "Async view completed"})
