from flask import Flask
from threading import Thread
import os
from flask import Flask
from threading import Thread
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is alive!"

def run_flask():
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))

Thread(target=run_flask, 
daemon=True).start()
import discord
from discord import app_commands
from discord.ext import commands

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is alive!"

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

Thread(target=run_flask, daemon=True).start()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Бот {bot.user} запущен")
    try:
        synced = await bot.tree.sync() 
        print(f"Синхронизировано {len(synced)} слеш-команд")
    except Exception as e:
        print(f"Ошибка синхронизации: {e}")

@bot.tree.command(name="пинг", description="Проверить, жив ли бот")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("Понг! 🏓 Бот в сети!")

@bot.tree.command(name="помощь", description="Список команд")
async def help_cmd(interaction: discord.Interaction):
    text = "**Команды AMMIT Bot:**\n`/пинг` - проверить бота\n`/помощь` - этот список\n`/инфо` - инфо о сервере"
    await interaction.response.send_message(text)

@bot.tree.command(name="инфо", description="Информация о сервере")
async def info(interaction: discord.Interaction):
    guild = interaction.guild
    await interaction.response.send_message(f"Сервер: **{guild.name}**\nУчастников: **{guild.member_count}**")

@bot.tree.command(name="zayavka", description="Подать заявку в клан")
@app_commands.describe(nick="Твой ник в игре", boev="Сколько у тебя боев", procent="Процент побед, например 58", uron="Средний урон за бой, например 1200")
async def zayavka(interaction: discord.Interaction, nick: str, boev: int, procent: int, uron: int):
    embed = discord.Embed(title="📋 Новая заявка в клан", color=0x00ff00)
    embed.add_field(name="Ник", value=nick, inline=False)
    embed.add_field(name="Боёв", value=str(boev), inline=True)
    embed.add_field(name="Процент побед", value=f"{procent}%", inline=True)
    embed.add_field(name="Средний урон", value=str(uron), inline=True)
    embed.add_field(name="От", value=interaction.user.mention, inline=False)
    channel = interaction.client.get_channel(800474453698936912)
    await channel.send(embed=embed)
    await interaction.response.send_message("Заявка отправлена ✅ Админы скоро посмотрят!", ephemeral=True)
    
    bot.run(DISCORD_TOKEN)
