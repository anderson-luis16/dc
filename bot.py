import discord
from discord.ext import commands
import requests

TOKEN = "SEU_TOKEN"
API = "https://SEU-SERVICO.onrender.com/create"
LOG_CHANNEL_ID = 123456789  # canal admin logs

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

# ================= CREATE KEY =================
@bot.command()
async def create(ctx, days: int):
    r = requests.post(API, json={"days": days})
    key = r.json()["key"]

    # manda no privado
    try:
        await ctx.author.send(f"🔑 Sua key ({days} dias): `{key}`")
        await ctx.reply("✔ Key enviada no seu privado.")
    except:
        await ctx.reply("❌ Não consegui te mandar DM.")

    # log
    channel = bot.get_channel(LOG_CHANNEL_ID)
    if channel:
        await channel.send(f"🟢 Key criada por {ctx.author} | `{key}` | {days} dias")

# ================= BLOCK =================
@bot.command()
async def block(ctx, key: str):
    requests.post(API.replace("create", "block"), json={"key": key})
    await ctx.reply("🚫 Key bloqueada.")

bot.run(TOKEN)