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
            "br = Excluded.br",*i)

    #search the actual br week
    async def week_now(self) :
        n = datetime.date.today()
        return await self.pool.fetchrow(
            "Select * from season where $1 between week_start and week_end",n
            )

    async def get_calendar(self):
        return await self.pool.fetch("select * from season")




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

    async def delete_role(self, id_role : int = None , d_id : int = None) :
        if id_role :
            await self.pool.execute("delete from ranks where rank_id = $1",id_role)
        if d_id :
            await self.pool.execute("delete from ranks where dis_rank_id = $1",id_role)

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
    
    async def delete_br(self, id_br : int = None , d_id : int = None) :
        if id_br :
            await self.pool.execute("delete from br_roles where br_id = $1",id_br)
        if d_id :
            await self.pool.execute("delete from br_roles where dis_br_id = $1",d_id)


class playerDB :

    def __init__(self,pool : asyncpg.Pool):
        self.pool = pool


    async def add_player(self,pl : tuple):
        row = await self.pool.fetchrow("Insert into players(discord_id,wt_name,name,time,rank,br" \
        ",joined_at,status,pts,age) Values" \
        "($1,$2,$3,$4,$5,$6,$7,$8,$9,$10) returning player_id",*pl)
        return row["player_id"]

    async def delete_player(self, d_id : int):
        await self.pool.execute("delete from players where player_id = $1",d_id)


    async def get_id(self,d_id):
        row = await self.pool.fetchrow("select player_id from players where discord_id = $1",d_id)
        return row["player_id"]


    async def add_newbie(self, nw : tuple):
        await self.pool.execute("Insert into newbies values ($1,$2,$3)",*nw)


    async def del_newbie(self,d_id):
        db_id = await self.get_id(d_id)
        await self.pool.execute("delete from newbies where player_id = $1",db_id)


    async def newbie_list(self):
        return await self.pool.fetch("Select discord_id , entry_date , end_date from newbies join players on newbies.player_id = players.player_id")


    #to update
    async def newbie_statistics(self, d_id : int):
        db_id = await self.get_id(d_id)
        row = await self.pool.fetchrow("Select pts from players where player_id = $1",db_id)
        return str(row["pts"])

    
    async def update_player(self , d_id , name : str = None ,role_id : int = None ,br_id : int = None, pts : int = None):
        db_id = await self.get_id(d_id)

        if name :
            await self.pool.execute("Update players set wt_name = $1 where player_id = $2",name,db_id)
        if br_id :
            br = await self.pool.fetchrow("select br_id from br_roles where dis_br_id = $1",br_id)
            await self.pool.execute("update players set br = $1 where player_id = $2",br["br_id"],db_id)
        if role_id :
            role = await self.pool.fetchrow("select rank_id from ranks where dis_rank_id = $1",role_id)
            await self.pool.execute("update players set rank = $1 where player_id = $2",role["rank_id"],db_id)
        if pts :
            await self.pool.execute("Update players set pts = $1 where player_id = $2",pts,db_id)

    async def player_list(self):
        return await self.pool.fetch("select * from players " \
                                    "join ranks on ranks.rank_id = players.rank " \
                                    "join br_roles on players.br = br_roles.br_id")


    async def get_player(self,d_id):
            try :
                db_id = await self.get_id(d_id)
            except Exception as e :
                return None
            else :
                return await self.pool.fetchrow("select * from players " \
                                                "join ranks on ranks.rank_id = players.rank " \
                                                "join br_roles on players.br = br_roles.br_id " \
                                                "where player_id = $1",db_id)


    async def add_vacation(self, vc : tuple):
        await self.pool.execute("Insert into vacation(player_id,start_date,end_date,reason) values ($1,$2,$3,$4)",*vc)

    async def get_vacation(self,db_id : int):
        return await self.pool.fetchrow("select * from vacation " \
                                 "where player_id = $1 and active = true",db_id)

    async def annulate_vacation(self,v_id : int):
        await self.pool.execute("Update vacation set active = false where vacation_id = $1",v_id)

    async def vacation_list(self):
        return await self.pool.fetch("Select discord_id , start_date , end_date , active from vacation join players on vacation.player_id = players.player_id")
    