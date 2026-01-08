import asyncio
import httpx
from django.http import JsonResponse

# View assíncrona do Django que demonstra operações I/O não bloqueantes
async def async_view(req):
    # Loop que simula uma operação demorada, aguardando 1 segundo a cada iteração
    for num in range(1, 6):
        await asyncio.sleep(1)  # Pausa assíncrona de 1 segundo
        print(num)  # Imprime o número atual

    # Faz uma requisição HTTP assíncrona para um serviço de teste
    async with httpx.AsyncClient() as client:
        r = await client.get("https://httpbin.org/")  # Requisição GET assíncrona
        print(r)  # Imprime a resposta da requisição

    # Retorna uma resposta JSON indicando que a view foi executada com sucesso
    return JsonResponse({"message": "Async view completed"})
