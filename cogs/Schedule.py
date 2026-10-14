import requests
from asyncio import to_thread
from bs4 import BeautifulSoup

import discord
from discord import app_commands
from discord.ext import commands

from db.queries import seasonDB


class Schedule(commands.Cog):

    def __init__(self,Bot):
        self.bot = Bot
        self.db = seasonDB(self.bot.pool)

    @app_commands.command(name="расписание",description="расписание ПБ в этом сезоне")
    async def schedule(self, interaction : discord.Interaction):
        r = await to_thread(requests.get,"https://forum.warthunder.ru/t/2509.json",timeout=10)
        data = r.json()["post_stream"]["posts"][0]["cooked"]

        text = BeautifulSoup(data,"html.parser")
        text = text.find_all("p")
        response= f"# Расписание ПБ :\n## {text[1].get_text()}\n\n{text[3].get_text()}"
        await interaction.response.send_message(response)



async def setup(bot):
    await bot.add_cog(Schedule(bot))
