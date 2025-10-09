import os
import discord
import random
from discord.ext import commands
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()  # Load environment variables from .env file 
TOKEN = os.getenv("DISCORD_TOKEN")

# Set up intents
intents = discord.Intents.default()
intents.message_content = True  # Enable access to message content  
intents.members = True # Enable access to member information


bot = commands.Bot(command_prefix="/", intents=intents)

# List of quotes
quotes = [
    "Keep pushing forward, no matter what.",
    "The harder you work for something, the greater you’ll feel when you achieve it.",
    "Don’t watch the clock; do what it does. Keep going.",
    "Success doesn’t just find you. You have to go out and get it."
]

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user.name} (ID: {bot.user.id})")
    
@bot.event
async def on_member_join(member):
    channel = discord.utils.get(member.guild.text_channels, name="general")
    if channel:
        await channel.send(f"🎉 Welcome to the server, {member.mention}!")
        
@bot.event
async def on_member_remove(member):
    channel = discord.utils.get(member.guild.text_channels, name="general")
    if channel:
        await channel.send(f"👋 {member.mention} has left the server.")   
        

# Respond Messages to chat

@bot.event
async def on_message(message):
    if message.author == bot.user: # Ignore messages from the bot itself
        return # Prevent bot from responding to its own messages and causing loops
    
    msg = message.content.lower() # Convert message to lowercase for easier matching
    if msg.startswith("/"): 
        await bot.process_commands(message)
        return
    
    if "hello" in msg or "hi" in msg:
        await message.channel.send(f"Hey there, {message.author.name}!")
    elif "how are you" in msg:
        await message.channel.send("I'm just a bot, but thanks for asking!")
    elif "inspire me" in msg:
        quote = random.choice(quotes)
        await message.channel.send(quote)
    elif "bye" in msg or "goodbye" in msg:
        await message.channel.send(f"Goodbye, {message.author.name}! See you next time.")
    
    await bot.process_commands(message)  # Ensure commands are still processed

@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello, {ctx.author.name}!, What can I do for you?")

@bot.command()
async def time(ctx):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    await ctx.send(f"Current date and time: {now}")
    
@bot.command()
async def quote(ctx):
    quote = random.choice(quotes)
    await ctx.send(quote)

@bot.command()
async def roll(ctx):
    num = random.randint(1, 6)
    await ctx.send(f"You rolled a number : {num}")

@bot.command()
async def flip(ctx):
    result = random.choice(["Heads", "Tails"])
    await ctx.send(f"The coin landed on: {result}")

bot.run(TOKEN)  # Bot token from environment variable

