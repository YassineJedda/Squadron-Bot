import discord
from discord import app_commands
from discord.ext import commands



class Schedule(commands.Cog):

    def __init__(self,Bot):
        self.bot = Bot






async def setup(bot : commands.Bot):
    bot.add_cog(Schedule(bot))
