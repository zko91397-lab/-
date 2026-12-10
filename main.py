import os
import discord
from discord.ext import commands
from gtts import gTTS

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user}')

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if message.content.startswith('سلام عليكم'):
        await message.channel.send('وعليكم السلام')
        tts = gTTS('وعليكم السلام', lang='ar')
        tts.save('welcome.mp3')

        if message.author.voice and message.author.voice.channel:
            channel = message.author.voice.channel
            voice_client = await channel.connect()
            voice_client.play(discord.FFmpegPCMAudio('welcome.mp3'))

    await bot.process_commands(message)

bot.run('MTU4MDM1NTAzMjk4ODEzMTM2MA.GJmmLz.El7FR2vMF6kVseQEiV4o7DCDPIxo3DmSapdUUU')
