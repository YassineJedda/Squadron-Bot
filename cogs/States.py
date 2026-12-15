import discord
from discord import app_commands
from discord.ext import commands


class States(commands.Cog):

    def __init__(self,bot):
        self.bot = bot


    vacation = app_commands.Group(name="отпуск",description="список команд работ с отпуском",
                                  default_permissions=discord.Permissions(administrator=True))

    reserve = app_commands.Group(name="запас",description="список команд работ с запасом",
                                 default_permissions=discord.Permissions(administrator=True))

    pending = app_commands.Group(name="расмотрение",description="список команд работ на вылет",
                                default_permissions=discord.Permissions(administrator=True))

    out = app_commands.Group(name="исключение",description="список команд работ с исключениями",
                                    default_permissions=discord.Permissions(administrator=True))



    @vacation.command(name="выдать",description="выдать игроку отпуск")
    @app_commands.describe(участник="упоминание игрока")
    async def add_vacation(self, interaction : discord.Interaction , участник : discord.Member) :
        pass
    


async def setup(bot : commands.Bot):
    await bot.add_cog(States(bot))