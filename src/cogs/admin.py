import discord
from discord.ext import commands
import os

class Admin(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @commands.command(name='ping')
    async def ping(self, ctx):
        """Check bot latency"""
        latency = round(self.bot.latency * 1000)
        await ctx.send(f"🏓 Pong! {latency}ms")
    
    @commands.command(name='commands', aliases=['cmds', 'info'])
    async def show_commands(self, ctx):
        """Show available commands"""
        embed = discord.Embed(title="🎵 Music Bot Commands", color=discord.Color.blue())
        embed.add_field(name="Music Commands", value=
            "`!play [song]` - Play a song\n"
            "`!queue` - Show queue\n"
            "`!skip` - Skip current song\n"
            "`!pause` - Pause playback\n"
            "`!resume` - Resume playback\n"
            "`!stop` - Stop and clear queue\n"
            "`!leave` - Leave voice channel", inline=False)
        embed.add_field(name="Utility Commands", value=
            "`!ping` - Check bot latency\n"
            "`!commands` - Show this message", inline=False)
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Admin(bot))