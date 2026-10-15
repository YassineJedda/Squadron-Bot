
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
    @app_commands.describe(rank="Упоминание роли")
    async def add_rank(self, interaction : discord.Interaction , rank : discord.Role):
        inp=(rank.name,rank.id)
        try :
            await self.funcs.add_role(inp)
        except Exception as e :
            print(e)
            await interaction.response.send_message("Ошибка в добавлении роли !",ephemeral=True)
        else :
            await interaction.response.send_message("Роль успешно добавлена !",ephemeral=True)


    @rank.command(name="удалить",description="Удалить роли в таблицу ролей")
    async def delete_rank(self, interaction : discord.Interaction , rank : discord.Role):
        pass


    @rank.command(name="список",description="список ролей в базе")
    async def rank_list(self, interaction : discord.Interaction):
        pass





    @new.command(name="добавить",description="Добавить новобранца на испытательный срок")
    async def add_newbie(self, interaction : discord.Interaction):
        pass




async def setup(bot : commands.Bot):
    await bot.add_cog(Players(bot))

    