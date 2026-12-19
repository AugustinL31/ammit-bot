.sync()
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

@bot.tree.command(name="заявка", description="Подать заявку в клан")
@app_commands.describe(ник="Твой ник в игре", боев="Сколько у тебя боев", процент="Процент побед, например 58", урон="Средний урон за бой, например 1200")
async def zayavka(interaction: discord.Interaction, ник: str, боев: int, процент: int, урон: int):
    embed = discord.Embed(title="📋 Новая заявка в клан", color=0x00ff00)
    embed.add_field(name="Ник", value=ник, inline=False)
    embed.add_field(name="Боёв", value=str(боев), inline=True)
    embed.add_field(name="Процент побед", value=f"{процент}%", inline=True)
    embed.add_field(name="Средний урон", value=str(урон), inline=True)
    embed.add_field(name="От", value=interaction.user.mention, inline=False)
    channel = interaction.client.get_channel(800474453698936912)
    await channel.send(embed=embed)
    await interaction.response.send_message("Заявка отправлена ✅ Админы скоро посмотрят!", ephemeral=True)
    bot.run(DISCORD_TOKEN)
