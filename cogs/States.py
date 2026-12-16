import discord
from discord import app_commands
from discord.ext import commands

from db.queries import playerDB
from datetime import datetime, timedelta
from babel.dates import format_date


class States(commands.Cog):

    def __init__(self,bot):
        self.bot = bot
        self.f_players = playerDB(self.bot.pool)

    vacation = app_commands.Group(name="отпуск",description="список команд работ с отпуском",
                                  default_permissions=discord.Permissions(administrator=True))

    # reserve = app_commands.Group(name="запас",description="список команд работ с запасом",
    #                             default_permissions=discord.Permissions(administrator=True))

    # pending = app_commands.Group(name="расмотрение",description="список команд работ на вылет",
    #                            default_permissions=discord.Permissions(administrator=True))

    # out = app_commands.Group(name="исключение",description="список команд работ с исключениями",
    #                                default_permissions=discord.Permissions(administrator=True))



    @vacation.command(name="выдать",description="выдать игроку отпуск")
    @app_commands.describe(участник="упоминание игрока",время="Единица Времени",длительность="Продолжительность отпуска",причина="Причина отпуска")
    @app_commands.choices(время=[
    app_commands.Choice(name="Дней", value="days"),
    app_commands.Choice(name="Недель", value="weeks"),
    app_commands.Choice(name="Месяцев", value="months")])
    async def add_vacation(self, interaction : discord.Interaction , участник : discord.Member , время : app_commands.Choice[str], длительность : app_commands.Range[int , 1 ,60],причина : str) :

        try :
            limits = {
            "days": 60,
            "weeks": 8,
            "months": 2
            }

            if длительность > limits[время.value]:
                await interaction.response.send_message(
                    f"Максимум: {limits[время.value]}",
                    ephemeral=True)
                return


            start_date = datetime.now().date()

            if время.value == "days":
                end_date = start_date + timedelta(days=длительность)
            elif время.value == "weeks":
                end_date = start_date + timedelta(weeks=длительность)
            elif время.value == "months":
                end_date = start_date + timedelta(days=длительность * 30)


            await участник.add_roles(interaction.guild.get_role(967506591693832281))
            await участник.remove_roles(interaction.guild.get_role(1390992443662405662))

            db_id = await self.f_players.get_id(участник.id)
            await self.f_players.add_vacation((db_id,start_date,end_date,причина))


            await interaction.response.send_message(
                f"Отпуск для {участник.mention} успешно выставлен на : \n**{время.name.capitalize()} : {длительность}** ",delete_after=10)
        except Exception as e :
            print(e)
            await interaction.response.send_message(
                f"Отпуск не был выставлен",
                ephemeral=True,delete_after=10)


    @vacation.command(name="снять",description="снять игроку отпуск")
    @app_commands.describe(участник="упоминание игрока")
    async def add_vacation(self, interaction : discord.Interaction , участник : discord.Member):
        try :
            db_id = await self.f_players.get_id(участник.id)

            check = await self.f_players.get_vacation(db_id)
            if check["vacation_id"] :
                await участник.add_roles(interaction.guild.get_role(1390992443662405662))
                await участник.remove_roles(interaction.guild.get_role(967506591693832281))
                await self.f_players.annulate_vacation(check["vacation_id"])
                await interaction.response.send_message(f"Отпуск успешно снять с {участник.mention}",ephemeral=True,delete_after=10)
            else :
                await interaction.response.send_message(f"{участник.mention} не находится в отпуске",ephemeral=True,delete_after=10)
        except Exception as e :
            print(e)
            await interaction.response.send_message(f"Отпуск не был снять",ephemeral=True,delete_after=10)


    @vacation.command(name="список",description="список игроков в отпуске")
    async def add_vacation(self, interaction : discord.Interaction):
        vc_list = await self.f_players.vacation_list()
        res = ""
        for i in vc_list :
            if i["active"] == True :
                res += f"{interaction.guild.get_member(i["discord_id"]).mention} : c **{format_date(i["start_date"],format="d MMMM",locale="ru_RU")}** до **{format_date(i["end_date"],format="d MMMM",locale="ru_RU")}**\n"
        if res != "":
            await interaction.response.send_message(res,ephemeral=True)
        else :
            await interaction.response.send_message("Список отпускников пустой",ephemeral=True,delete_after=10)
    
async def setup(bot : commands.Bot):
    await bot.add_cog(States(bot))