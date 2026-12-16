from dotenv import load_dotenv
import os

import discord
from discord.ext import commands

import asyncpg


class Bot(commands.Bot):

    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True
        super().__init__(command_prefix="!",intents=intents)
        self.pool = None

    async def setup_hook(self):
        self.pool = await asyncpg.create_pool(dsn=os.getenv("database"))
        await self.load_extension("cogs.Basics")
        await self.load_extension("cogs.Schedule")
        await self.load_extension("cogs.Roles")
        await self.load_extension("cogs.Players")
        await self.load_extension("cogs.Updates")
        await self.load_extension("cogs.States")
        await self.load_extension("cogs.Statistics")
        await self.tree.sync()
    
    async def on_ready(self):
        print(f"{self.user.name} подключился к серверу под id {self.user.id}")

    async def close(self):
        if self.pool is not None:
            await self.pool.close()

        await super().close()

if __name__ == "__main__" :
    load_dotenv(dotenv_path="config.env")
    TOKEN = os.getenv("token")
    bot = Bot()
    bot.run(TOKEN)