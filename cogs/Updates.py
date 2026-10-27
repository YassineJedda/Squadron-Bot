import requests
from asyncio import to_thread
from bs4 import BeautifulSoup

import discord
from discord import app_commands
from discord.ext import commands

from db.queries import seasonDB
from datetime import date

class Updates(commands.Cog):

    def __init__(self,Bot):
        self.bot = Bot
        self.funcs = seasonDB(self.bot.pool)


    update = app_commands.Group(name="обновить",description="команды обновления данных",
                                default_permissions=discord.Permissions(administrator=True),guild_only=True)


    async def fetch_page(self):
        r = await to_thread(requests.get,"https://forum.warthunder.ru/t/2509.json",timeout=10)
        data = r.json()["post_stream"]["posts"][0]["cooked"]
        return BeautifulSoup(data,"html.parser")


    @update.command(name="расписание",description="обновляет расписания в базе данных")
    @app_commands.default_permissions(administrator=True)
    async def update_cal(self, interaction : discord.Interaction):
        try :
            y=date.today().year
            text = await self.fetch_page()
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
            print(e)
            await interaction.response.send_message("Произошла ошибка в обновлении",ephemeral=True,delete_after=10)
        else :
            await interaction.response.send_message("Обновление расписание произошло успешно !",ephemeral=True,delete_after=10)




async def setup(bot):
    await bot.add_cog(Updates(bot))