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



class player_list(ui.View):

    def __init__(self,pages):
        super().__init__(timeout=300)
        self.pages = pages
        self.current_page = 0

    @ui.button(style=discord.ButtonStyle.secondary,emoji="⬅️")
    async def left_clicked(self,interaction : discord.Interaction, button : discord.Button):
        if self.current_page > 0:
            self.current_page-=1
            await interaction.response.edit_message(embed=self.pages[self.current_page],view=self)
        else :
            await interaction.response.defer()

    @ui.button(style=discord.ButtonStyle.secondary,emoji="➡️")
    async def right_clicked(self,interaction : discord.Interaction, button : discord.Button):
        if self.current_page < len(self.pages) - 1:
            self.current_page+=1
            await interaction.response.edit_message(embed=self.pages[self.current_page],view=self)
        else :
            await interaction.response.defer()