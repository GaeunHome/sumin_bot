import discord
from discord.ext import commands
from core.classes import Cog_Extension, SETTING_PATH
import json, asyncio, datetime

class Task(Cog_Extension):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # 記下上次發送的日期，每天到時間都會再發一次
        self.last_sent_date = None

        async def time_interval():
            await self.bot.wait_until_ready()
            with open(SETTING_PATH, 'r', encoding='utf8') as jfile:
                self.channel = self.bot.get_channel(int(json.load(jfile)['channel']))
            while not self.bot.is_closed():
                now = datetime.datetime.now()
                with open(SETTING_PATH, 'r', encoding='utf8') as jfile:
                    jdata = json.load(jfile)
                if now.strftime('%H%M') == jdata['time'] and self.last_sent_date != now.date():
                    await self.channel.send('안녕하세요')
                    self.last_sent_date = now.date()
                await asyncio.sleep(1)

        self.bg_task = asyncio.create_task(time_interval())

    @commands.command()
    async def set_channel(self, ctx, ch:int):
        self.channel = self.bot.get_channel(ch)
        await ctx.send(f'Set Channel: {self.channel.mention}')

    @commands.command()
    async def set_time(self, ctx, time):
        # 改了時間就允許當天在新時間再發一次
        self.last_sent_date = None
        with open(SETTING_PATH, 'r', encoding='utf8') as jfile:
            jdata = json.load(jfile)
        jdata['time'] = time
        with open(SETTING_PATH, 'w', encoding='utf8') as jfile:
            json.dump(jdata, jfile, indent=4)


async def setup(bot):
    await bot.add_cog(Task(bot))
