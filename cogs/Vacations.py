import discord
from discord import app_commands
from discord.ext import commands


class Vacation(commands.Cog):

    def __init__(self,bot):
        self.bot = bot


    vacation = app_commands.Group(name="отпуск",description="список команд работ с отпуском",
                                  default_permissions=discord.Permissions(administrator=True))

    reserve = app_commands.Group(name="запас",description="список команд работ с запасом",
                                 default_permissions=discord.Permissions(administrator=True))

    out = app_commands.Group(name="уволнение",description="список команд работ с исключением",
                                default_permissions=discord.Permissions(administrator=True))



    @vacation.command(name="выдать",description="выдать игроку отпуск")
    @app_commands.describe(участник="упоминание игрока")
    async def add_vacation(self, interaction : discord.Interaction , Участник : discord.Member) :
        pass
    


async def setup(bot : commands.Bot):
    await bot.add_cog(Vacation(bot))