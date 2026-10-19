import discord
from discord.ext import commands
from discord import app_commands

from db.queries import playerDB
from db.queries import rolesDB

import datetime


class Players(commands.Cog):

    def __init__(self,bot):
        self.bot = bot
        self.funcs_p = playerDB(self.bot.pool)
        self.funcs_r = rolesDB(self.bot.pool)


    newbie = app_commands.Group(name="новобранец",description="список команд работы с новобранцами",
                                default_permissions=discord.Permissions(administrator=True),guild_only=True)


    @newbie.command(name="роли",description="выдать роли для новобранца")
    async def add_roles_newbie(self, interaction : discord.Interaction , игрок : discord.Member):
        await игрок.add_roles(interaction.guild.get_role(1065566636830113842),interaction.guild.get_role(1329816231569784852),interaction.guild.get_role(1390992443662405662))
        await interaction.response.send_message("Роли успешно добавлены !",ephemeral=True)


    @newbie.command(name="регистрация",description="добавить новобранца в базу и выставить ИС")
    @app_commands.describe(пригласивщий="упоминание пригласивщего новобранца",
                           игрок="упоминание новобранца",
                           wt_ник="никнейм в тундре",
                           имя="имя новобранца",
                           возраст="возраст новобранца",
                           мск="часовой пояс в мск",
                           utc="часовой пояс в utc")
    async def add_newbie(self, interaction : discord.Interaction, пригласивщий : discord.Member , игрок : discord.Member ,
                         wt_ник : str , имя : str ,возраст : int, мск : int = None , utc : int = None):

        if not мск and not utc :
            await interaction.response.send_message("Выберите часовой пояс по мск или utc",ephemeral=True) 
        else :
            if utc and мск :
                await interaction.response.send_message("Нельзя выбирать utc и мск одновременно",ephemeral=True) 
            elif utc :
               мск =  utc + 3

        player = []
        player.append(игрок.id)
        player.append(wt_ник)
        player.append(имя)
        player.append(мск)
        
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
                player.append(i[0])
                break

        start_test = datetime.date.today()
        end_test = start_test + datetime.timedelta(days=14)

        player.append(start_test)
        player.append("active")
        player.append(0)
        player.append(возраст)

        player = tuple(player)
        player_id = await self.funcs_p.add_player(player)
        newbie = (player_id,start_test,end_test)

        await self.funcs_p.add_newbie(newbie)
        ch = interaction.guild.get_channel(1463544324041216010)
        await ch.send(
        f"1. {пригласивщий.mention}\n"+
        f"2. {игрок.mention}\n"+
        f"3. {возраст}\n"+
        f"4. {player[6]}"
        )




















async def setup(bot : commands.Bot):
    await bot.add_cog(Players(bot))