import requests
from asyncio import to_thread
from bs4 import BeautifulSoup

import discord
from discord import app_commands
from discord.ext import commands

from db.queries import seasonDB
from datetime import date


class Schedule(commands.Cog):

    def __init__(self,Bot):
        self.bot = Bot
        self.funcs = seasonDB(self.bot.pool)


    async def fetch_page(self):
        r = await to_thread(requests.get,"https://forum.warthunder.ru/t/2509.json",timeout=10)
        data = r.json()["post_stream"]["posts"][0]["cooked"]
        return BeautifulSoup(data,"html.parser")



    @app_commands.command(name="расписание",description="расписание ПБ в этом сезоне")
    @app_commands.describe(видимый="сделать сообщение видимым всем или нет")
    async def schedule(self, interaction : discord.Interaction,видимый : bool = False):
        text = await self.fetch_page()
        text = text.find_all("p")
        response= f"# Расписание ПБ :\n## {text[1].get_text()}\n\n{text[3].get_text()}"
        await interaction.response.send_message(response,ephemeral=not видимый)



    @app_commands.command(name="бр",description="показывает текущий бр на ПБ")
    @app_commands.describe(видимый="сделать сообщение видимым всем или нет")
    async def br(self, interaction : discord.Interaction,видимый : bool = False):
        res = await self.funcs.week_now()
        br = res["br"]
        await interaction.response.send_message(f"## На полковых сейчас БР : {br}",ephemeral= not видимый)


async def setup(bot):
    await bot.add_cog(Schedule(bot))
