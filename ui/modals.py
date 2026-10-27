from discord import ui
import discord


class Add_newbie_modal (ui.Modal , title="Анкета Новобранца"):

    def __init__(self,func):
        super().__init__(timeout=360)
        self.func = func


    nick = ui.Label(text="Ник в War Thunder", component=ui.TextInput())
    name = ui.Label(text="Имя", component=ui.TextInput())
    age = ui.Label(text="Возраст", component=ui.TextInput())
    time = ui.Label(text="Часовой Пояс",component=ui.TextInput(),description="Примеры : UTC +2 , МСК -3 (UTC/МСК пробел цифра)")
    spec = ui.Label(text="Специальность",component=ui.TextInput(),description="Варианты : Танкист - Летчик - Универсал")

        
    async def on_submit(self, interaction : discord.Interaction):
        try :
            if 0 <= int(self.age.component.value) <=100 or self.spec.component.value.lower() not in ("танкист","летчик","универсал"):
                err = await self.func(self.nick.component.value,
                                self.name.component.value,
                                int(self.age.component.value),
                                self.time.component.value,
                                self.spec.component.value)
            else :
                raise Exception("неправильные входные данные")
        except Exception as e :
            print(e)
            await interaction.response.send_message("Ошибка в составлении анкеты или ее отправке, повторите попытку",ephemeral=True,delete_after=10)
        else :
            await interaction.response.send_message(err+"Игрок успешно зарегестрирован",ephemeral=True,delete_after=10)


    async def on_error(self, interaction, error):
        print(error)
        await interaction.response.send_message("Ошибка в отправки анкеты !",ephemeral=True,delete_after=10)
        


class Add_player_modal(ui.Modal, title="Ваши данные"):

    def __init__(self,func,member):
        super().__init__(timeout=360)
        self.func = func
        self.member = member
        
    nick = ui.Label(text="Ник в War Thunder",description="Вписать в точности как в игре", component=ui.TextInput())
    name = ui.Label(text="Имя", component=ui.TextInput())
    age = ui.Label(text="Возраст", component=ui.TextInput())
    time = ui.Label(text="Часовой Пояс",component=ui.TextInput(),description="Примеры : UTC +2 , МСК -3")

    async def on_submit(self, interaction:discord.Interaction):
        try :
            if 0 <= int(self.age.component.value) <=100 or self.spec.component.value.lower() not in ("танкист","летчик","универсал"):
                await self.func(self.member,self.nick.component.value,
                                self.name.component.value,
                                int(self.age.component.value),
                                self.time.component.value)
            else :
                raise Exception("неправильные входные данные")
        except Exception as e :
            print(e)
            await interaction.response.send_message("Ошибка в составлении записи или ее отправке, повторите попытку",ephemeral=True,delete_after=10)
        else :
            await interaction.response.send_message("Игрок успешно зарегестрирован в базу данных",ephemeral=True,delete_after=10)
        