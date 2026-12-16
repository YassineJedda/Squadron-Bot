import discord
from discord.ext import commands
from discord import app_commands



class Basics(commands.Cog):

    def __init__(self,bot : commands.Bot):
        self.bot = bot

    #todo add other metrics
    @app_commands.command(name="пинг",description="Проверяет работает ли бот или нет")
    async def ping(self,interaction : discord.Interaction):
        await interaction.response.send_message(f"Задержка бота : {self.bot.latency:.2f} с")



    #todo embed style and docs link with better explanation
    #@app_commands.command(name="справка",description="Небольшая информация о боте")
    #async def information(self,interaction : discord.Interaction):
    #    await interaction.response.send_message(
    #        f"**Приветствую !**\n"
    #        f"Данный бот создан для автоматизации процессов внутри игрового сообщества Ginja и облегчение работы администрации сервера а так же учёт статистики и управление составом\n\n"
    #        f"**Документация : ** ссылка на документацию"
    #        ,ephemeral=True
    #    )

async def setup(bot : commands.Bot):
    await bot.add_cog(Basics(bot))