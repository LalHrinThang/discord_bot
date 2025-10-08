import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file 

intents = discord.Intents.default()
intents.message_content = True  # needed for reading commands

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'✅ Logged in as {bot.user} (ID: {bot.user.id})')

@bot.command()
async def ping(ctx):
    await ctx.send("Pong! 🏓")

# Run the bot
TOKEN = os.getenv("DISCORD_TOKEN")
if not TOKEN:
    print("❌ Please set the DISCORD_TOKEN environment variable.")
else:
    bot.run(TOKEN)
