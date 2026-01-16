import discord
import aiohttp
import os

ROBLX_ENDPOINT_1 = "https://viki-gbct.onrender.com/push"
ROBLX_ENDPOINT_2 = "https://skibidilxnce.loca.lt/push"

TARGET_GUILD_ID = 1425489118993059912
TARGET_CHANNEL_ID = 1459912243067228384

intents = discord.Intents.default()
intents.messages = True
intents.message_content = True

client = discord.Client(intents=intents)

async def send_to_servers(content):
    async with aiohttp.ClientSession() as session:
        for url in (ROBLX_ENDPOINT_1, ROBLX_ENDPOINT_2):
            try:
                async with session.post(url, json={"content": content}) as resp:
                    print("Sent to", url, resp.status)
            except Exception as e:
                print("Failed", url, e)

@client.event
async def on_ready():
    print("Logged in as", client.user)

@client.event
async def on_message(message):
    if (
        message.guild
        and message.guild.id == TARGET_GUILD_ID
        and message.channel.id == TARGET_CHANNEL_ID
        and message.embeds
    ):
        embed = message.embeds[0]
        text = ""

        if embed.title:
            text += embed.title + "\n"
        if embed.description:
            text += embed.description + "\n"
        for f in embed.fields:
            text += f.name + "\n" + f.value + "\n"

        await send_to_servers(text)

client.run(os.environ["DISCORD_TOKEN"])
