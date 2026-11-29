import asyncio, time
from hieuxyz_rpc import Client, ClientOptions

async def main():
    client = Client(ClientOptions(token="YOUR TOKEN HERE", always_reconnect=True))
    await client.run()
    (client.rpc
        .set_application_id("1445160676522856458")
        .set_name("Grand Theft Auto VI")
        .set_type(0)
        .set_platform("ps5")
        .set_timestamps(int(time.time() * 1000))
        .set_large_image("mp:external/RudOSlaJER1OIu5z4xhGl_AmVrxmhHAE08opkpOSC9c/https/image.api.playstation.com/vulcan/ap/rnd/202606/1818/9f51f0ccdb65bd29c36a0907a738c2902a712f03e2fd6470.png", "Grand Theft Auto VI"))
    await client.rpc.build()
    while True:
        await asyncio.sleep(3600)

asyncio.run(main())