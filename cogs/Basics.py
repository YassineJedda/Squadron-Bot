import discord
from discord.ext import commands
from discord import app_commands



class Basics(commands.Cog):

    def __init__(self,bot):
        self.bot = bot


    @app_commands.command(name="ping",description="Проверяет работает ли бот или нет")
    async def ping(self,interaction : discord.Interaction):
        await interaction.response.send_message("pong")

    @app_commands.command(name="hello",description="Привествует тебя")
    async def hello(self,interaction : discord.Interaction):
        await interaction.response.send_message(f"Привет {interaction.user.name}, рад тебя видеть !")


async def setup(bot : commands.Bot):
    await bot.add_cog(Basics(bot))