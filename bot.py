from flask import Flask
from threading import Thread
import os
import discord
from discord import app_commands
from discord.ext import commands

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is alive!"

def run_flask():
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))

Thread(target=run_flask, daemon=True).start()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.members = True
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Бот {bot.user} запущен!")
    try:
        synced = await bot.tree.sync()
        print(f"Синхронизировано {len(synced)} слеш-команд")
    except Exception as e:
        print(f"Ошибка синхронизации: {e}")

@bot.tree.command(name="ping", description="Проверить, жив ли бот")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("Понг! 🏓 Бот в сети!")

@bot.tree.command(name="help", description="Помощь по боту")
async def help_cmd(interaction: discord.Interaction):
    text = "**Команды AMMIT Bot:**\n/ping - проверить бота\n/help - этот список\n/info - информация о сервере\n/zayavka - подать заявку в клан"
    await interaction.response.send_message(text)

@bot.tree.command(name="info", description="Информация о сервере")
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
ROLE_ID = 1022531082316431412

class AdminView(discord.ui.View):
    def __init__(self, user_id):
        super().__init__(timeout=None)
        self.user_id = user_id

    @discord.ui.button(label="✅ Принять", style=discord.ButtonStyle.green, custom_id="accept_btn")
    async def accept_btn(self, interaction: discord.Interaction, button: discord.ui.Button):
        if not interaction.user.guild_permissions.manage_roles:
            await interaction.response.send_message("Только для админов!", ephemeral=True)
            return
        guild = interaction.guild
        member = guild.get_member(self.user_id)
        if not member:
                try:
                        member = await guild.fetch_member(self.user_id)
                except:
                        member = None
        role = guild.get_role(ROLE_ID)
        if member and role:
            await member.add_roles(role)
            try:
                await member.send("🎉 Добро пожаловать в клан **AMMIT**! Заявка принята, роль выдана!")
            except:
                pass
            await interaction.response.send_message(f"✅ {member.mention} принят, роль выдана!", ephemeral=True)
            button.disabled = True
            self.children[1].disabled = True
            await interaction.message.edit(view=self)
        else:
            await interaction.response.send_message("Не нашёл человека или роль! Проверь, что бот выше роли в списке.", ephemeral=True)

    @discord.ui.button(label="❌ Отклонить", style=discord.ButtonStyle.red, custom_id="reject_btn")
    async def reject_btn(self, interaction: discord.Interaction, button: discord.ui.Button):
        if not interaction.user.guild_permissions.manage_roles:
            await interaction.response.send_message("Только для админов!", ephemeral=True)
            return
        guild = interaction.guild
        member = guild.get_member(self.user_id)
        if member:
            try:
                await member.send("К сожалению, твоя заявка в клан **AMMIT** пока отклонена. Попробуй позже!")
            except:
                pass
        await interaction.response.send_message("❌ Заявка отклонена.", ephemeral=True)
        button.disabled = True
        self.children[0].disabled = True
        await interaction.message.edit(view=self)

class ZayavkaModal(discord.ui.Modal, title="Заявка в клан"):
    nick = discord.ui.TextInput(label="Твой ник в игре", placeholder="Например: AMMIT_Pro")
    boev = discord.ui.TextInput(label="Сколько у тебя боев", placeholder="Например: 5000")
    procent = discord.ui.TextInput(label="Процент побед", placeholder="Например: 58")
    uron = discord.ui.TextInput(label="Средний урон", placeholder="Например: 1200")

    async def on_submit(self, interaction: discord.Interaction):
        embed = discord.Embed(title="📋 Новая заявка в клан", color=0x00ff00)
        embed.add_field(name="Ник", value=self.nick.value, inline=False)
        embed.add_field(name="Боёв", value=self.boev.value, inline=True)
        embed.add_field(name="Процент побед", value=f"{self.procent.value}%", inline=True)
        embed.add_field(name="Средний урон", value=self.uron.value, inline=True)
        embed.add_field(name="От", value=interaction.user.mention, inline=False)
        channel = interaction.client.get_channel(800474453698936912)
        await channel.send(embed=embed, view=AdminView(interaction.user.id))
        await interaction.response.send_message("Заявка отправлена ✅ Админы скоро посмотрят!", ephemeral=True)

class ZayavkaView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="📋 Подать заявку", style=discord.ButtonStyle.green, custom_id="zayavka_btn")
    async def zayavka_btn(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(ZayavkaModal())

@bot.tree.command(name="setup_zayavka", description="Создать сообщение с кнопкой заявки")
async def setup_zayavka(interaction: discord.Interaction):
    embed = discord.Embed(title="Хочешь в клан AMMIT?", description="Нажми кнопку ниже и заполни заявку!\nАдмины посмотрят её как можно скорее.", color=0x2b2d31)
    await interaction.channel.send(embed=embed, view=ZayavkaView())
    await interaction.response.send_message("Готово ✅ Кнопка создана!", ephemeral=True)
    
bot.run(DISCORD_TOKEN)
