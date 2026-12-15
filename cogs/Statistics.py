import discord
import requests
from discord import app_commands
from discord.ext import commands


class Statistics(commands.Cog):

    def __init__(self,bot):
        self.bot = bot
    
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



async def setup(bot : commands.Bot):
    await bot.add_cog(Statistics(bot))