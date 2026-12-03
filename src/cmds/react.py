import discord
from discord.ext import commands
from core.classes import Cog_Extension, ROOT_DIR, SETTING_PATH
import json, random

with open(SETTING_PATH, 'r', encoding='utf8') as jfile:
    jdata = json.load(jfile)

class React(Cog_Extension):

    @commands.command()
    async def photo(self, ctx):
        await ctx.message.delete()
        chosen_image_path = random.choice(jdata['Pic'])
        pic = discord.File(str(ROOT_DIR / chosen_image_path))  # 相對路徑以專案根目錄為準
        await ctx.send(file=pic)

async def setup(bot):
    await bot.add_cog(React(bot))