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
            response += f"{week["week_id"]} неделя мах БР **{week["br"]:.1f}**  ({date.strftime(week["week_start"],"%d.%m")} --- {date.strftime(week["week_end"],"%d.%m")})\n"
        
        await interaction.response.send_message(response,ephemeral=not видимый)



    @app_commands.command(name="бр",description="показывает текущий бр на ПБ")
    @app_commands.describe(видимый="сделать сообщение видимым всем или нет")
    async def br(self, interaction : discord.Interaction,видимый : bool = False):
        res = await self.funcs.week_now()
        br = res["br"]
        await interaction.response.send_message(f"## На полковых сейчас БР : {br:.1f}",ephemeral= not видимый)



    @app_commands.command(name="рейтинг",description="показывает позицию и рейтинг полка")
        async def squadron_rating(self, interaction : discord.Interaction):
            await interaction.response.defer(ephemeral=True)
    
            i = 0
            while True :
                i+=1
                url = f"https://warthunder.com/en/community/getclansleaderboard/dif/_hist/page/{i}/sort/dr_era5"
                response = requests.get(url, timeout=10)
                data = response.json()
                found = False
                target_clan = "Gin from a Jar"
    
                for clan in data["data"]:
                    if clan["name"].casefold() == target_clan.casefold():
                        pos = int(clan["pos"])
                        found = True
                        break
                if found : break
    
    
            l = []
            k = []
            for clan in data["data"]:
                if pos + 4 > int(clan["pos"]) > pos - 4:
                    l.append(clan)
    
    
            if len(l) < 7 and pos - 3 < int(data["data"][0]["pos"]):
            
                url = f"https://warthunder.com/en/community/getclansleaderboard/dif/_hist/page/{i-1}/sort/dr_era5"
                response = requests.get(url, timeout=10)
                previous_data = response.json()
    
                for clan in previous_data["data"]:
                    if pos - 3 <= int(clan["pos"]) <= pos + 3:
                        k.append(clan)
                for i in l :
                    k.append(i)
                l = k
    
    
            if len(l) < 7 and pos + 3 > int(data["data"][-1]["pos"]):
            
                url = f"https://warthunder.com/en/community/getclansleaderboard/dif/_hist/page/{i+1}/sort/dr_era5"
                response = requests.get(url, timeout=10)
                next_data = response.json()
    
                for clan in next_data["data"]:
                    if pos - 3 <= int(clan["pos"]) <= pos + 3:
                        l.append(clan)
    
            m=[]
            for clan in l:
                if clan["pos"] != pos:
                    m.append(f'{int(clan["pos"]) + 1}  {clan["tagl"].upper()}  {clan["astat"]["dr_era5_hist"]}')
                else :
                    m.append(f'### {int(clan["pos"]) + 1}  {clan["tagl"].upper()}  {clan["astat"]["dr_era5_hist"]}')
            
    
            await interaction.followup.send("## Позиция и Рейтинг Полка :\n\n"+'\n'.join(m))  
    


async def setup(bot):
    await bot.add_cog(Schedule(bot))
