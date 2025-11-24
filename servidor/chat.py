import asyncio
import websockets
import random

clientes = set()

async def manejar_cliente(websocket):
    username = f"Usuario_{random.randint(100, 999)}"
    clientes.add(websocket)
    
    await broadcast(f"✅ {username} se ha unido al chat")

    try:
        async for mensaje in websocket:
            await broadcast(f"{username}: {mensaje}")
    except:
        pass
    finally:
        clientes.remove(websocket)
        await broadcast(f"❌ {username} se ha desconectado")

async def broadcast(mensaje):
    if clientes:
        await asyncio.wait([ws.send(mensaje) for ws in clientes])

async def main():
    async with websockets.serve(manejar_cliente, "localhost", 8000):
        print("Servidor WebSocket iniciado en ws://localhost:8000")
        await asyncio.Future()

asyncio.run(main())