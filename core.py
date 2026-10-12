import discord
from dotenv import load_dotenv
import os
from discord.ext import commands


class Bot(commands.Bot):

    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True
        super().__init__(command_prefix="!",intents=intents)

    async def setup_hook(self):
        await self.load_extension("cogs.Basics")
        await self.tree.sync()
    
    async def on_ready(self):
        print(f"{self.user.name} подключился к серверу под id {self.user.id}")


if __name__ == "__main__" :
    load_dotenv(dotenv_path="config.env")
    TOKEN = os.getenv("token")
    bot = Bot()
    bot.run(TOKEN)