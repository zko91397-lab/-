import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_message(message):

    if message.author == bot.user:
        return
    if message.content.startswith('سلام عليكم'):
        await message.channel.send('وعليكم السلام')
    await bot.process_commands(message)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user}')

bot.run('MTU4MDM1NTAzMjk4ODEzMTM2MA.G3xat0.ZBpJwSHOr5QNJsKYYg9qhnGQUL8dRxf0WJ0zKQ')
