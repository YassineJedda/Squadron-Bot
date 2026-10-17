import discord
from discord.ext import commands
from discord import app_commands

from db.queries import playerDB




class Players(commands.Cog):

    def __init__(self,bot):
        self.bot = bot
        self.funcs = playerDB(self.bot.pool)


        newbie = app_commands.Group(name="новобранец")



    async def add_newbie():
        pass

















async def setup(bot : commands.Bot):
    await bot.add_cog(Players(bot))