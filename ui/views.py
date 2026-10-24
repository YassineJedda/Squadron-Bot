from discord import ui
import discord



class Newbie_accept_view(ui.View):

    def __init__(self,funcA,funcB,newbie):
        super().__init__(timeout=300)
        self.func_a = funcA
        self.func_c = funcB
        self.newbie = newbie
        

    @ui.button(style=discord.ButtonStyle.success,label="Принять")
    async def confirm_button(self,interaction : discord.Interaction , button : ui.Button):
        await self.func_a(interaction,self.newbie)
        self.stop()

    @ui.button(style=discord.ButtonStyle.danger,label="Отклонить")
    async def cancel_button(self, interaction : discord.Interaction , button : ui.Button):
        await self.func_c(interaction,self.newbie)
        self.stop()