import requests
from asyncio import to_thread
from bs4 import BeautifulSoup

import discord
from discord import app_commands
from discord.ext import commands , tasks

from db.queries import seasonDB , playerDB , rolesDB
from datetime import date , time
from zoneinfo import ZoneInfo
from rapidfuzz import process , fuzz

class Updates(commands.Cog):

    def __init__(self,Bot):
        self.bot = Bot
        self.f_season = seasonDB(self.bot.pool)
        self.f_roles = rolesDB(self.bot.pool)
        self.f_players = playerDB(self.bot.pool)
        self.update_points_task.start()
        self.newbies_time_ended.start()



    async def update_players_points(self):
        r = await to_thread(requests.get,"https://warthunder.com/en/community/claninfo/Gin%20from%20a%20Jar",timeout=10)
        file = BeautifulSoup(r.text,"html.parser")
        table = file.find_all("div",class_="squadrons-members__grid-item")
        l = []
        for i in table :
            k = i.get_text(strip=True)
            l.append(k)
        names = [i.strip("@psn") for i in l[7::6]]
        pts= l[8::6]
        data = {name : int(pt) for name , pt in zip(names,pts)}
        players = await self.f_players.player_list()
        players = [(i["wt_name"],i["discord_id"])for i in players]
        rejected = []
        for player in players :
            pl = process.extractOne(player[0],data.keys(),scorer=fuzz.ratio)
            if pl[1] > 90 :
                await self.f_players.update_player(player[1],name=pl[0],pts=data[pl[0]])
            else :
                rejected.append(player[0])
        return rejected


    
    @commands.Cog.listener()
    async def on_member_join(self, member : discord.Member):
        dm = await member.create_dm()
        res = "Добро пожаловать на дискорд сервер полка **Ginja**, ваша заявка была принята\n"
        res += f"Просим вас зайти в канал {member.guild.get_channel(1525619768705548298).mention} что бы пройти собеседование и вас ввели в курс дела !"
        dm.send(res)
        admin_chat = member.guild.get_channel(1463544706905407550)
        await admin_chat.send(f"Игрок был добавлен на сервер, перейдите в {member.guild.get_channel(1525619768705548298).mention}")



    @commands.Cog.listener()
    async def on_member_update(self, before : discord.Member , after : discord.Member):

        br_ids = [item["dis_br_id"] for item in await self.f_roles.get_br()]
        roles_ids = [item["dis_rank_id"] for item in await self.f_roles.get_roles()]

        existed_role = [item for item in roles_ids if item in [i.id for i in before.roles]]
        existed_br = [item for item in br_ids if item in [i.id for i in before.roles]]


        existing_role = [item for item in roles_ids if item in [i.id for i in after.roles]]
        existing_br = [item for item in br_ids if item in [i.id for i in after.roles]]

        if existed_role != existing_role and existing_role :
            await self.f_players.update_player(after.id,role_id=existing_role[0])

        if existed_br != existing_br and existing_br:
            await self.f_players.update_player(after.id,br_id=existing_br[0])



    @tasks.loop(time=time(20,30,tzinfo=ZoneInfo("Africa/Tunis")))
    async def update_points_task(self):
        rejected = await self.update_players_points()
        log = await self.bot.fetch_channel(1463544324041216010)

        if len(rejected) == 0 :
            await log.send("Очки обновлены успешно")
        else :
            await log.send("## ! Очки обновлены для части игроков !\n"+
                    f"Cледующием игрокам не было обновлено количество очков в виду несхожести никнейма в игре и в базе данных :\n\n{"\n".join(["- "+i for i in rejected])}\n\n"+
                    "Обновите их ники и обновите очки в ручную")


    @tasks.loop(time=time(10,00,tzinfo=ZoneInfo("Africa/Tunis")))
    async def newbies_time_ended(self):
        newbies = await self.f_players.newbie_list()
        newbies = [(item["discord_id"],item["end_date"]) for item in newbies]

        players_id=[]
        today = date.today()

        for newbie in newbies :
            if newbie[1] <= today :
                players_id.append(newbie[0])

        guild = self.bot.get_guild(967506591349891104)
        players = [f"- <@{item}>" for item in players_id]

        info = await self.bot.fetch_channel(1463544324041216010)
        if len(players) != 0:
            await info.send("У данных новобранцев заканчивается испытательный срок :\n"+f"{"\n".join(players)}"+"\nВызовите команду **/новобранец решить** и предпримите решение",allowed_mentions=discord.AllowedMentions.none())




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

                await self.f_season.set_season_weeks((int(w_id),date.strptime(f"{w_s}.{y}","%d.%m.%Y"),date.strptime(f"{w_e}.{y}","%d.%m.%Y"),round(float(br),1)))
        except Exception as e:
            print(e)
            await interaction.response.send_message("Произошла ошибка в обновлении",ephemeral=True,delete_after=10)
        else :
            await interaction.response.send_message("Обновление расписание произошло успешно !",ephemeral=True,delete_after=10)


    @update.command(name="очки",description="обновляет очки игрокам в базе данных")
    @app_commands.default_permissions(administrator=True)
    async def update_points(self, interaction : discord.Interaction):

        rejected = await self.update_players_points()

        if len(rejected) == 0 :
            await interaction.response.send_message("Очки обновлены успешно",ephemeral=True,delete_after=10)
        else :
            await interaction.response.send_message("## ! Очки обновлены для части игроков !\n"+
                                                    f"Cледующием игрокам не было обновлено количество очков в виду несхожести никнейма в игре и в базе данных :\n\n{"\n".join(["- "+i for i in rejected])}\n\n"+
                                                    "Обновите их ники и обновите очки повторно",ephemeral=True)



    @update.command(name="игрока",description="обновить данные игрока в базе данных")
    @app_commands.default_permissions(administrator=True)
    @app_commands.describe(участник="упоминание участника",никнейм="новый никнейм участника")
    async def player_profile(self, interaction : discord.Interaction , участник : discord.Member,никнейм : str ):
        await self.f_players.update_player(участник.id,name=никнейм)
        await interaction.response.send_message("Обновление произошло успешно",ephemeral=True,delete_after=10)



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
    await bot.add_cog(Updates(bot))