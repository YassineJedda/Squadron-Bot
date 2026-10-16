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


####### todo resolve two schedule commands #######
    @app_commands.command(name="расписание",description="расписание ПБ в этом сезоне")
    @app_commands.describe(видимый="сделать сообщение видимым всем или нет")
    async def schedule(self, interaction : discord.Interaction,видимый : bool = False):
        r = await to_thread(requests.get,"https://forum.warthunder.ru/t/2509.json",timeout=10)
        data = r.json()["post_stream"]["posts"][0]["cooked"]

        text = BeautifulSoup(data,"html.parser")
        text = text.find_all("p")
        response= f"# Расписание ПБ :\n## {text[1].get_text()}\n\n{text[3].get_text()}"
        await interaction.response.send_message(response,ephemeral=not видимый)



    @app_commands.command(name="расписание_обн",description="обновляет расписания в базе данных")
    async def update(self, interaction : discord.Interaction):
        try :
            r = await to_thread(requests.get,"https://forum.warthunder.ru/t/2509.json",timeout=10)
            data = r.json()["post_stream"]["posts"][0]["cooked"]
            y=date.today().year
            

            text = BeautifulSoup(data,"html.parser")
            text = text.find_all("p")[-1]
            lines = text.get_text().split("\n")
            for i in lines :
                j = i.split(" ")
                if j[0].isdigit() :
                    w_id=j[0]
                    br=j[4]
                    w_s=j[5][1:]
                    w_e=j[7][:-1]
                else:
                    w_id=len(lines)
                    br=j[5]
                    w_s=j[6][1:]
                    w_e=j[8][:-1]

                await self.funcs.set_season_weeks((int(w_id),date.strptime(f"{w_s}.{y}","%d.%m.%Y"),date.strptime(f"{w_e}.{y}","%d.%m.%Y"),round(float(br),1)))
        except Exception as e:
            print(e) #todo logging instead of print
            await interaction.response.send_message("Произошла ошибка в обновлении",ephemeral=True,delete_after=10)
        else :
            await interaction.response.send_message("Обновление расписание произошло успешно !",ephemeral=True,delete_after=10)



    @app_commands.command(name="бр",description="показывает текущий бр на ПБ")
    @app_commands.describe(видимый="сделать сообщение видимым всем или нет")
    async def br(self, interaction : discord.Interaction,видимый : bool = False):
        res = await self.funcs.week_now()
        br = res["br"]
        await interaction.response.send_message(f"## На полковых сейчас БР : {br}",ephemeral= not видимый)


async def setup(bot):
    await bot.add_cog(Schedule(bot))
