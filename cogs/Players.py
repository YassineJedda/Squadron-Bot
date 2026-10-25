import discord
from discord.ext import commands
from discord import app_commands

from db.queries import playerDB , rolesDB
from ui.modals import Add_newbie_modal , Add_player_modal
from ui.views import Newbie_accept_view , player_add_view

import datetime
import math
from babel.dates import format_date


class Players(commands.Cog):

    def __init__(self,bot):
        self.bot = bot
        self.funcs_p = playerDB(self.bot.pool)
        self.funcs_r = rolesDB(self.bot.pool)



    newbie = app_commands.Group(name="новобранец",description="список команд работы с новобранцами",
                                default_permissions=discord.Permissions(administrator=True),guild_only=True)
    player = app_commands.Group(name="игрок",description="список команд работы с игроками",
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
                            if int(t[1]) > 0 and t[1][0] !="+":
                                return "+" + t[1] +" "+res
                            if not t[1] or int(t[1]) == 0:
                                return res
                            return t[1]+" "+res
                        
                        emojis={"танкист":"⛓","летчик":"🛦","универсал":"⚙"}
                        e = emojis[spec.lower()]
                        if e :
                            nick = f"{e} {wt_ник} | {имя.capitalize()} | {time_format(t)}"
                            if len(nick) <= 32 :
                                await игрок.edit(nick=nick)
                                return None
                            else :
                                return "**Внимание :** Длина ника больше допустимого - меняй в ручную\n"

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


        async def accept(interaction : discord.Interaction , member : discord.Member):
            try : 
                await member.remove_roles(interaction.guild.get_role(1065566636830113842))
                await member.add_roles(interaction.guild.get_role(967506591714783299))
                await self.funcs_p.del_newbie(member.id)

                roles = await self.funcs_r.get_roles()
                role = ""
                d_id = interaction.guild.get_role(967506591714783299).id
                for i in roles :
                    if i["dis_rank_id"] == d_id :
                        role = i["rank_id"]
                        break
                await self.funcs_p.update_player(member.id,role)
            except Exception as e :
                print(e)
                await interaction.response.send_message("Ошибка выполнение команды",ephemeral=True,delete_after=10)
            else :
                await interaction.response.send_message(f"Игрок {member.mention} был принять на постоянной основе",ephemeral=True,delete_after=10)


        async def deny(interaction : discord.Interaction , member : discord.Member):
            await interaction.response.send_message(content=f"{member.mention} исключен из полка",ephemeral=True,delete_after=10)


        if interaction.guild.get_role(1065566636830113842) in member.roles :
            response = f"## Статистика игрока {member.mention} на данный момент :\n\n Количество набранных очков на ПБ : " + await self.funcs_p.newbie_statistics(member.id)
            await interaction.response.send_message(response,ephemeral=True,view=Newbie_accept_view(accept,deny,member),delete_after=300)
        else :
            await interaction.response.send_message("Данный игрок не является новобранцем",ephemeral=True,delete_after=10)



    @player.command(name="добавить",description="добавить уже существующих игроков в базу")
    @app_commands.describe(member="упоминание игрока")
    async def players_add(self, interaction : discord.Interaction , member : discord.Member = None):


        async def player_add(member : discord.Member,nick,name,age,time):
            player = []
            if not member :
                member = interaction.user
            player.append(member.id)
            player.append(nick)
            player.append(name.capitalize())

            t = time.split(" ")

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
                top_role = [role.id for role in member.roles if role.id not in (1047204734450274304,1373634301786062931,967506591714783293)][-1]
                for i in roles :
                    if i["dis_rank_id"] == top_role :
                        player.append(int(i["rank_id"]))
                        
                brs = await self.funcs_r.get_br()
                br = [(i["br_id"] , i["dis_br_id"]) for i in brs]
                for i in br:
                    if member.get_role(int(i[1])) :
                        b = int(i[1])
                        player.append(i[0])
                        break

                player.append(member.joined_at)      
                player.append("active")
                player.append(0)
                player.append(age)


                # отправка в базу
                player = tuple(player)
                print(player)
                await self.funcs_p.add_player(player)


        await interaction.response.send_message(f"Перед продолжением проверьте стоит ли у вас роль с вашим бр'ом\n"+
                                                f"если ее нет перейдите и проставьте ее в канале {interaction.guild.get_channel(1463573032734822484).mention}",ephemeral=True,delete_after=300,
                                                view=player_add_view(Add_player_modal(player_add , member)))



    @player.command(name="список",description="список игроков")
    async def player_list(self, interaction : discord.Interaction):

        def build_pages(rows, per_page: int = 20):
            pass


        players = await self.funcs_p.player_list()

        if not players :
            await interaction.response.send_message("Список пустой",ephemeral=True,delete_after=10)


        
        

async def setup(bot : commands.Bot):
    await bot.add_cog(Players(bot))