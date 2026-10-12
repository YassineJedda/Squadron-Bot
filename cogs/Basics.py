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


    @app_commands.command(name="info",description="Cвод информации об игроке")
    async def info(self,interaction : discord.Interaction):
        ls = interaction.user.top_role
        await interaction.response.send_message(
            f"""
                никнейм : {interaction.user.display_name}
                id : {interaction.user.id}
                главная роль : {ls.mention}
                аккаунт создан : {interaction.user.created_at}
                {interaction.user.display_avatar}
            """)
        


async def setup(bot : commands.Bot):
    await bot.add_cog(Basics(bot))