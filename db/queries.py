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
    async def week_now(self) :
        n = datetime.date.today()
        return await self.pool.fetchrow(
            "Select * from season where $1 between week_start and week_end",n
            )




class rolesDB :

    def __init__(self, pool : asyncpg.Pool):
        self.pool = pool


    async def add_roles(self, i : list[tuple[str,int]]):
        for role in i :
            await self.pool.execute(
                "Insert into ranks(name,dis_rank_id)" \
                "Values ($1,$2)" \
                "on conflict(dis_rank_id) " \
                "do update set " \
                "name = Excluded.name," \
                "dis_rank_id = Excluded.dis_rank_id;",role[0],role[1]
            )

    async def get_roles(self) :
         return await self.pool.fetch(
            "Select * from ranks"
        )

    async def delete_role(self, id) :
        await self.pool.execute(
            "delete from ranks where rank_id = $1",id
        )

    async def add_br(self, i : list[tuple[str,int]]):
        for role in i :
            await self.pool.execute(
                "Insert into br_roles(name,dis_br_id)" \
                "Values ($1,$2)" \
                "on conflict(dis_br_id) " \
                "do update set " \
                "name = Excluded.name," \
                "dis_br_id = Excluded.dis_br_id;",role[0],role[1]
            )

    async def get_br(self) :
        return await self.pool.fetch(
            "Select * from br_roles"
        )
    
    async def delete_br(self, id) :
        await self.pool.execute(
            "delete from br_roles where br_id = $1",id
        )




class playerDB :

    def __init__(self,pool):
        self.pool = pool