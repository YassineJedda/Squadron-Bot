import discord
from discord.ext import commands
from discord import app_commands

from db.queries import playerDB
from db.queries import rolesDB
from ui.modals import Add_newbie_modal

import datetime
from babel.dates import format_date


class Players(commands.Cog):

    def __init__(self,bot):
        self.bot = bot
        self.funcs_p = playerDB(self.bot.pool)
        self.funcs_r = rolesDB(self.bot.pool)


    newbie = app_commands.Group(name="новобранец",description="список команд работы с новобранцами",
                                default_permissions=discord.Permissions(administrator=True),guild_only=True)


    @newbie.command(name="роли",description="выдать роли для новобранца")
    async def add_roles_newbie(self, interaction : discord.Interaction , игрок : discord.Member):
        try :
            await игрок.add_roles(interaction.guild.get_role(1065566636830113842),interaction.guild.get_role(1329816231569784852),interaction.guild.get_role(1390992443662405662))
        except Exception as e :
             print(e)
             await interaction.response.send_message("Ошибка добавления ролей",ephemeral=True , delete_after=10)
        else :
            await interaction.response.send_message("Роли успешно добавлены !",ephemeral=True , delete_after=10)



    @newbie.command(name="регистрация",description="добавить новобранца в базу и выставить ИС")
    @app_commands.describe(пригласивщий="упоминание пригласивщего новобранца",
                           игрок="упоминание новобранца")
    async def add_newbie(self, interaction : discord.Interaction, пригласивщий : discord.Member , игрок : discord.Member):
        
        async def add_newbie_func(wt_ник,имя,возраст,время,spec):

                    player = []
                    player.append(игрок.id)
                    player.append(wt_ник)
                    player.append(имя)

                    t = время.split(" ")
                    if len(t) == 1 :
                        t.append("0")
                    if not int(t[1]).is_integer() or t[0].lower() not in ("utc","мск"):
                        raise Exception("Часовой пояс неправильно введен")
                    else :
                        if t[0].lower() == "utc" :
                            player.append(int(t[1])+3)
                        elif t[0].lower() == "мск" :
                            player.append(int(t[1]))
                        
                        roles = await self.funcs_r.get_roles()
                        role = [(i["rank_id"] , i["name"]) for i in roles]
                        for i in role :
                            if i[1] == "Новобранец" :
                                player.append(int(i[0]))
                                break
                                
                        brs = await self.funcs_r.get_br()
                        br = [(i["br_id"] , i["dis_br_id"]) for i in brs]
                        for i in br:
                            if игрок.get_role(int(i[1])) :
                                b = int(i[1])
                                player.append(i[0])
                                break
                                
                        start_test = datetime.date.today()
                        end_test = start_test + datetime.timedelta(days=14)

                        player.append(start_test)
                        player.append("active")
                        player.append(0)
                        player.append(возраст)


                        # отправка в базу
                        player = tuple(player)
                        player_id = await self.funcs_p.add_player(player)
                        newbie = (player_id,start_test,end_test)
                        await self.funcs_p.add_newbie(newbie)


                        # добавить инфу об принятии 
                        ch = interaction.guild.get_channel(1463544324041216010)
                        await ch.send(
                        f"1. {пригласивщий.mention}\n"+
                        f"2. {игрок.mention}\n"+
                        f"3. {возраст}\n"+
                        f"4. {interaction.guild.get_role(b).mention}"
                        )

                        # смена никнейма
                        def time_format(t):
                            res = t[0].upper()
                            if int(t[1]) > 0 :
                                return "+" + t[1] +" "+res
                            if not t[1] or int(t[1]) == 0:
                                return res
                            return t[1]+" "+ res
                        
                        emojis={"танкист":"⛓","летчик":"🛦","универсал":"⚙"}
                        e = emojis[spec.lower()]
                        if e :
                            await игрок.edit(nick=f"{e} {wt_ник} | {имя.capitalize()} | {time_format(t)}")

        await interaction.response.send_modal(Add_newbie_modal(add_newbie_func))



    @newbie.command(name="список",description="показывает список новобранцев")
    @app_commands.describe(видимый="сделать сообщение видимым всем или нет")
    async def newbie_list(self,interaction : discord.Interaction,видимый : bool =False):
        nw_list = await self.funcs_p.newbie_list()
        if nw_list :
            res = ""
            for i in nw_list :
                res += f"{interaction.guild.get_member(i["discord_id"]).mention} : c **{format_date(i["entry_date"],format="d MMMM",locale="ru_RU")}** до **{format_date(i["end_date"],format="d MMMM",locale="ru_RU")}**\n"
            await interaction.response.send_message(res,ephemeral=not видимый)
        else :
            await interaction.response.send_message("Список новобранцев пустой",ephemeral=True,delete_after=10)




    @newbie.command(name="решить",description="принять или нет новобранца")
    @app_commands.describe(member="упоминание игрока")
    async def decide(self , interaction : discord.Interaction , member : discord.Member):
        pass














async def setup(bot : commands.Bot):
    await bot.add_cog(Players(bot))