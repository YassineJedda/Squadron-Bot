from discord import ui
import discord


class Newbie_reg(ui.View):

    def __init__(self,modal):
        super().__init__(timeout=600)
        self.modal = modal

    @ui.button(style=discord.ButtonStyle.success,label="Продолжить")
    async def confirm_button(self,interaction : discord.Interaction , button : ui.Button):
        self.stop()
        await interaction.response.send_modal(self.modal)


class Newbie_accept_view(ui.View):

    def __init__(self,funcA,funcB,newbie):
        super().__init__(timeout=300)
        self.func_a = funcA
        self.func_c = funcB
        self.newbie = newbie
        

    @ui.button(style=discord.ButtonStyle.success,label="Принять")
    async def confirm_button(self,interaction : discord.Interaction , button : ui.Button):
        self.stop()
        await self.func_a(interaction,self.newbie)
        

    @ui.button(style=discord.ButtonStyle.danger,label="Исключить")
    async def cancel_button(self, interaction : discord.Interaction , button : ui.Button):
        self.stop()
        await self.func_c(interaction,self.newbie)
        



class player_add_view(ui.View):

    def __init__(self,modal):
        super().__init__(timeout=300)
        self.modal = modal


    @ui.button(style=discord.ButtonStyle.success,label="Продолжить")
    async def next_button(self , interaction : discord.Interaction , button : ui.Button):
        self.stop()
        await interaction.response.send_modal(self.modal)
        


    @ui.button(style=discord.ButtonStyle.danger,label="Отмена")
    async def cancel(self, interaction : discord.Interaction , button : ui.Button):
        self.stop()
        await interaction.response.send_message("Действие отменено",ephemeral=True, delete_after=10)




class FilterRoles(ui.Select):

    def __init__(self,view : player_list):

        options = [
            discord.SelectOption(label="📌 Без Фильтра", value="default"),
            discord.SelectOption(label="Комбриг", value="967506591752544256"),
            discord.SelectOption(label="Зам. Командира", value="967506591731556399"),
            discord.SelectOption(label="Подполковник", value="967506591731556398"),
            discord.SelectOption(label="Майор", value="1419988991704305704"),
            discord.SelectOption(label="Капитан", value="1151975073088012439"),
            discord.SelectOption(label="Лейтенант", value="1151974863704166481"),
            discord.SelectOption(label="Сержант", value="967506591731556393"),
            discord.SelectOption(label="Рядовой", value="967506591714783299"),
            discord.SelectOption(label="Новобранец", value="1065566636830113842"),
            discord.SelectOption(label="БР 14.7 - 13.7", value="1286135127725965312"),
            discord.SelectOption(label="БР 13.3 - 12.7", value="1202615904928796713"),
            discord.SelectOption(label="БР 12.3 - 11.7", value="1179702149874192434"),
            discord.SelectOption(label="БР 11.3 - 10.7", value="1088174229884764180"),
            discord.SelectOption(label="БР 10.3 - 9.7", value="1088174113111162920"),
            discord.SelectOption(label="БР 9.3 - 8.7", value="1088173912459841546"),
            discord.SelectOption(label="БР 8.3 - 7.7", value="1088173793572294656"),
            discord.SelectOption(label="БР 7.3 - 6.7", value="1088173693907243008"),
            discord.SelectOption(label="БР 6.3 - 5.7", value="1088173543382073434"),
            discord.SelectOption(label="БР 5.3 - 4.7", value="1088172625383137370"),
            discord.SelectOption(label="БР 4.3 - 3.7", value="1088172537634107554"),
            discord.SelectOption(label="БР 3.3 - 2.7", value="1088172341810434138"),
            discord.SelectOption(label="БР 2.3 - 1.7", value="1088172267277668434"),
            discord.SelectOption(label="БР 1.3 - 1.0", value="1088172116907675678"),
        ]

        super().__init__(placeholder="Фильтры",max_values=3,options=options)
        self.pview = view

    async def callback(self, interaction : discord.Interaction):
        
        if "default" not in self.values :
            roles = [int(item) for item in self.values]
        else :
            roles = []

        self.pview.pages = await self.pview.build(roles)
        self.pview.current_page = 0
        await interaction.response.edit_message(embed=self.pview.pages[self.pview.current_page],view=self.pview)

class player_list(ui.View):

    def __init__(self,pages,build,players):
        super().__init__(timeout=300)
        self.pages = pages
        self.build = build
        self.players = players
        self.current_page = 0

        self.add_item(FilterRoles(self))

    @ui.button(id=1,style=discord.ButtonStyle.secondary,emoji="⬅️")
    async def left_clicked(self,interaction : discord.Interaction, button : discord.Button):
        if self.current_page > 0:
            self.current_page-=1
            await interaction.response.edit_message(embed=self.pages[self.current_page],view=self)
        else :
            await interaction.response.defer()

    @ui.button(id=2,style=discord.ButtonStyle.secondary,emoji="➡️")
    async def right_clicked(self,interaction : discord.Interaction, button : discord.Button):
        if self.current_page < len(self.pages) - 1:
            self.current_page+=1
            await interaction.response.edit_message(embed=self.pages[self.current_page],view=self)
        else :
            await interaction.response.defer()
