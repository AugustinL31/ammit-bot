from flask import Flask
from threading import Thread
import os
import discord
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
intents.members = True
intents.presences = True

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

bot.run(DISCORD_TOKEN)
