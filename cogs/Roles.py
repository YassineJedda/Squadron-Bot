
import discord
from discord.ext import commands
from discord import app_commands

from db.queries import rolesDB


class Roles(commands.Cog):

    def __init__(self,bot):
        self.bot = bot
        self.funcs = rolesDB(self.bot.pool)


    rank = app_commands.Group(name="звание",description="Список команд для работы с основными званиями полка",
                              default_permissions=discord.Permissions(administrator=True),
                              guild_only=True)

    br = app_commands.Group(name="роль_бр",description="Список команд для работы с бр ролями",
                                  default_permissions=discord.Permissions(administrator=True),
                                  guild_only=True)



    @rank.command(name="добавить",description="Добавить / обновить роли в таблице ролей")
    @app_commands.describe(роль1="упоминание роли",роль2="упоминание роли",роль3="упоминание роли")
    async def add_rank(self, interaction : discord.Interaction , 
                       роль1 : discord.Role,
                       роль2 : discord.Role = None,
                       роль3 : discord.Role = None):
        rank_list=[]
        emojis="🆕🛡️🏅⭐✨💫🌟💎⚜️"
        rank_list.append((роль1.name.strip(emojis),роль1.id))
        if роль2 :
            rank_list.append((роль2.name.strip(emojis),роль2.id))
        if роль3 :
            rank_list.append((роль3.name.strip(emojis),роль3.id))
        try :
                await self.funcs.add_roles(rank_list)
        except Exception as e :
            print(e)
            await interaction.response.send_message("Ошибка в выполнении команды !",ephemeral=True,delete_after=10)
        else :
            await interaction.response.send_message("Операция успешно выполнена !",ephemeral=True,delete_after=10)


    @rank.command(name="удалить",description="Удалить роли в таблице ролей")
    @app_commands.describe(id="укажите индекс роли")
    async def delete_rank(self, interaction : discord.Interaction , id : int):
        try :
            await self.funcs.delete_role(id)
        except Exception as e :
            print(e)
            await interaction.response.send_message("Роли не существует или не была удалена",ephemeral=True,delete_after=10)
        else :
            print(interaction.user.display_name,"удалил роль")
            await interaction.response.send_message("Роль успешно удалена !",ephemeral=True,delete_after=10)


    @rank.command(name="список",description="список ролей в базе")
    async def rank_list(self, interaction : discord.Interaction):
        res = await self.funcs.get_roles()
        a=""
        for i in res :
            check = interaction.guild.get_role(i["dis_rank_id"])
            if check :
                a += f"{check.mention} | id : {str(i["dis_rank_id"])} | Индекс : {str(i["rank_id"])} \n"
            else :
                await self.funcs.delete_role(d_id=i["dis_rank_id"])
        if a :
            await interaction.response.send_message(a,ephemeral=True)
        else :
            await interaction.response.send_message("Список ролей пуст",ephemeral=True,delete_after=10)


    @br.command(name="добавить",description="Добавить / обновить бр в таблицу")
    @app_commands.describe(роль1="упоминание роли",роль2="упоминание роли",роль3="упоминание роли")
    async def add_rank(self, interaction : discord.Interaction , 
                       роль1 : discord.Role,
                       роль2 : discord.Role = None,
                       роль3 : discord.Role = None):
        br_list=[]
        br_list.append((роль1.name,роль1.id))
        if роль2 :
            br_list.append((роль2.name,роль2.id))
        if роль3 :
            br_list.append((роль3.name,роль3.id))

        try :
            await self.funcs.add_br(br_list)
        except Exception as e :
            print(e)
            await interaction.response.send_message("Ошибка в выполнении команды !",ephemeral=True,delete_after=10)
        else :
            await interaction.response.send_message("Операция успешно выполнена !",ephemeral=True,delete_after=10)


    @br.command(name="удалить",description="Удалить бр в таблице")
    @app_commands.describe(id="укажите индекс роли")
    async def delete_rank(self, interaction : discord.Interaction , id : int):
        try :
            await self.funcs.delete_br(id)
        except Exception as e :
            print(e)
            await interaction.response.send_message("Роли не существует или не была удалена",ephemeral=True,delete_after=10)
        else :
            print(interaction.user.display_name,"удалил роль бр")
            await interaction.response.send_message("Роль успешно удалена !",ephemeral=True,delete_after=10)


    @br.command(name="список",description="список ролей в базе")
    async def rank_list(self, interaction : discord.Interaction):
        res = await self.funcs.get_br()
        a=""
        for i in res :
            check = interaction.guild.get_role(i["dis_br_id"])
            if check :
                a += f"{check.mention} | id : {str(i["dis_br_id"])} | Индекс : {str(i["br_id"])} \n"
            else :
                await self.funcs.delete_br(d_id=i["dis_br_id"])
        if a :
            await interaction.response.send_message(a,ephemeral=True)
        else :
            await interaction.response.send_message("Список ролей пуст",ephemeral=True,delete_after=10)



async def setup(bot : commands.Bot):
    await bot.add_cog(Roles(bot))

    