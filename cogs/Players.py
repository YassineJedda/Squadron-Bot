
import discord
from discord.ext import commands
from discord import app_commands

from db.queries import rankDB


class Players(commands.Cog):

    def __init__(self,bot):
        self.bot = bot
        self.funcs = rankDB(self.bot.pool)

######################"todo security"##############################

    new = app_commands.Group(name="новобранец",description="Список команд связанных с новобранцами")
    rank = app_commands.Group(name="роль",description="Список команд для работы с основными ролями полка")


    @rank.command(name="добавить",description="Добавить роли в таблицу ролей")
    @app_commands.describe(роль1="упоминание роли",роль2="упоминание роли",роль3="упоминание роли")
    async def add_rank(self, interaction : discord.Interaction , 
                       роль1 : discord.Role,
                       роль2 : discord.Role = None,
                       роль3 : discord.Role = None):
        rank_list=[]
        rank_list.append((роль1.name,роль1.id))
        if роль2 :
            rank_list.append((роль2.name,роль2.id))
        if роль3 :
            rank_list.append((роль3.name,роль3.id))
        try :
                await self.funcs.add_roles(rank_list)
        except Exception as e :
            print(e) #todo logging
            await interaction.response.send_message("Ошибка в выполнении команды !")
        else :
            await interaction.response.send_message("Операция успешно выполнена !")


    @rank.command(name="удалить",description="Удалить роли в таблице ролей")
    async def delete_rank(self, interaction : discord.Interaction , rank : discord.Role):
        pass


    @rank.command(name="список",description="список ролей в базе")
    async def rank_list(self, interaction : discord.Interaction):
        res = await self.funcs.get_roles()
        a=""
        for i in res :
            a = a + "index : "+ str(i["rank_id"]) + " | " + interaction.guild.get_role(i["dis_rank_id"]).mention + " id : " + str(i["dis_rank_id"]) + "\n"
        if a :
            await interaction.response.send_message(a)
        else :
            await interaction.response.send_message("Список ролей пуст")





    @new.command(name="добавить",description="Добавить новобранца на испытательный срок")
    async def add_newbie(self, interaction : discord.Interaction):
        pass




async def setup(bot : commands.Bot):
    await bot.add_cog(Players(bot))

    