import asyncpg


class seasonDB :

    def __init__(self,pool : asyncpg.Pool):
        self.pool = pool



    async def set_season_weeks(self,weeks_list):
        