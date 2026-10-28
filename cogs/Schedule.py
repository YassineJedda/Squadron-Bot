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





    @app_commands.command(name="расписание",description="расписание ПБ в этом сезоне")
    @app_commands.describe(видимый="сделать сообщение видимым всем или нет")
    async def schedule(self, interaction : discord.Interaction,видимый : bool = False):
        text = await self.funcs.get_calendar()
        response = "## Расписание Полковых Боев :\n"
        response += f"**Сезон :**  {date.strftime(text[0]["week_start"],"%d.%m.%Y")}  -->  {date.strftime(text[-1]["week_end"],"%d.%m.%Y")}\n\n"

        for week in text :
            response += f"{week["week_id"]} неделя мах БР **{round(week["br"],1)}**  ({date.strftime(week["week_start"],"%d.%m")} --- {date.strftime(week["week_end"],"%d.%m")})\n"
        
        await interaction.response.send_message(response,ephemeral=not видимый)



    @app_commands.command(name="бр",description="показывает текущий бр на ПБ")
    @app_commands.describe(видимый="сделать сообщение видимым всем или нет")
    async def br(self, interaction : discord.Interaction,видимый : bool = False):
        res = await self.funcs.week_now()
        br = res["br"]
        await interaction.response.send_message(f"## На полковых сейчас БР : {br}",ephemeral= not видимый)


async def setup(bot):
    await bot.add_cog(Schedule(bot))
