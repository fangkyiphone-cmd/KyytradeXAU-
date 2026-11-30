
import discord
import os

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"KyTradeXAU aktif: {client.user}")
    await client.change_presence(
        activity=discord.Game(name="XAUUSD Trading")
    )

@client.event
async def on_message(message):
    if message.author.bot:
        return

    if message.content.lower() == "!ping":
        await message.channel.send(
            "KyTradeXAU ONLINE! 🚀"
        )

if TOKEN:
    client.run(TOKEN)
else:
    print("DISCORD_TOKEN belum diatur!")
