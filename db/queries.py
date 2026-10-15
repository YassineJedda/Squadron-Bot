import asyncpg
import datetime

class seasonDB :

    def __init__(self,pool : asyncpg.Pool):
        self.pool = pool


    #season table insert or update from a tuple
    async def set_season_weeks(self, i : tuple):
            await self.pool.execute(
            "Insert into season(week_id,week_start,week_end,br)" \
            "Values ($1,$2,$3,$4)" \
            "on conflict(week_id) " \
            "do update set " \
            "week_start = Excluded.week_start," \
            "week_end = Excluded.week_end," \
            "br = Excluded.br",i[0],i[1],i[2],i[3])

    #search the actual br week
    async def week_now(self) -> tuple :
        n = datetime.date.today()
        res = await self.pool.fetchrow(
            "Select * from season where $1 between week_start and week_end",n
            )
        return res

