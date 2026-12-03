import discord
from discord.ext import commands
from pathlib import Path

# 專案根目錄（src/ 的上一層），setting.json 放在這裡；不受執行時所在目錄影響
ROOT_DIR = Path(__file__).resolve().parents[2]
SETTING_PATH = ROOT_DIR / 'setting.json'

class Cog_Extension(commands.Cog):
    def __init__(self, bot):
        self.bot = bot