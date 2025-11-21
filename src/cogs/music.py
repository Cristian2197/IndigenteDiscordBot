import discord
from discord.ext import commands
import yt_dlp
import asyncio
from typing import Optional
import os

# Get FFmpeg path
FFMPEG_PATH = os.path.join(os.getenv('LOCALAPPDATA'), 'ffmpeg', 'ffmpeg.exe')
if not os.path.exists(FFMPEG_PATH):
    FFMPEG_PATH = 'ffmpeg'  # Fallback to system PATH

class Music(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.queue = []
        self.is_playing = False
        self.current_song = None
        
        self.ydl_opts = {
            'format': 'bestaudio[ext=m4a]/bestaudio[ext=webm]/bestaudio',
            'noplaylist': True,
            'default_search': 'ytsearch',
            'quiet': False,
            'no_warnings': False,
            'socket_timeout': 30,
            'http_headers': {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            },
            'extractor_args': {
                'youtube': {
                    'player_skip': ['js'],
                }
            }
        }
    
    async def search_youtube(self, query: str):
        """Search YouTube and return the first result"""
        with yt_dlp.YoutubeDL(self.ydl_opts) as ydl:
            try:
                info = ydl.extract_info(query, download=False)
                if 'entries' in info:
                    return info['entries'][0]
                return info
            except Exception as e:
                return None
    
    @commands.command(name='play')
    async def play(self, ctx, *, query: str):
        """Play a song from YouTube"""
        async with ctx.typing():
            song = await self.search_youtube(query)
            
            if not song:
                await ctx.send("❌ Could not find the song.")
                return
            
            self.queue.append(song)
            await ctx.send(f"✅ Added to queue: **{song['title']}**")
            
            if not ctx.voice_client or not ctx.voice_client.is_playing():
                await self.play_next(ctx)
    
    async def play_next(self, ctx):
        """Play the next song in queue"""
        if not self.queue:
            self.is_playing = False
            return
        
        song = self.queue.pop(0)
        self.current_song = song
        
        # Ensure bot is connected to voice
        if not ctx.voice_client:
            if ctx.author.voice:
                try:
                    await ctx.author.voice.channel.connect()
                except Exception as e:
                    print(f"Error connecting to voice: {e}")
                    await ctx.send(f"❌ Could not connect to voice channel: {e}")
                    return
            else:
                await ctx.send("❌ You must be in a voice channel.")
                return
        
        try:
            # Extract the direct playable URL using yt-dlp
            with yt_dlp.YoutubeDL(self.ydl_opts) as ydl:
                info = ydl.extract_info(song['url'], download=False)
                print(f"Info keys: {list(info.keys())}")
                
                # Try to get the best audio URL
                url = None
                if 'url' in info:
                    url = info['url']
                    print(f"Using direct URL: {url[:100]}")
                elif 'formats' in info and info['formats']:
                    # Get audio-only formats
                    for fmt in info['formats']:
                        if fmt.get('vcodec') == 'none' and fmt.get('acodec') != 'none':
                            url = fmt['url']
                            print(f"Using audio format: {fmt.get('format_id')}")
                            break
                    
                    # Fallback to first format if no audio-only found
                    if not url:
                        url = info['formats'][0]['url']
                        print(f"Using first format")
                
                if not url:
                    raise Exception("Could not extract audio URL from video")
                    
        except Exception as e:
            print(f"Error extracting audio: {type(e).__name__}: {e}")
            await ctx.send(f"❌ Error extracting audio: {e}")
            await self.play_next(ctx)
            return
        
        try:
            # Simple FFmpeg options - discord.py handles most defaults
            before_options = "-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5"
            
            print(f"Creating FFmpeg source with: {FFMPEG_PATH}")
            print(f"URL: {url[:100] if url else 'None'}")
            
            source = discord.FFmpegPCMAudio(
                url, 
                before_options=before_options,
                executable=FFMPEG_PATH
            )
            
            def after_playing(error):
                if error:
                    print(f"Player error: {error}")
                else:
                    print(f"Finished playing: {self.current_song['title']}")
                asyncio.run_coroutine_threadsafe(self.play_next(ctx), self.bot.loop)
            
            print(f"Starting playback...")
            ctx.voice_client.play(source, after=after_playing)
            await ctx.send(f"🎵 Now playing: **{song['title']}**")
            self.is_playing = True
            print(f"✅ Playing: {song['title']}")
            
        except Exception as e:
            print(f"Detailed error: {type(e).__name__}: {e}")
            import traceback
            traceback.print_exc()
            await ctx.send(f"❌ Error playing audio: {e}")
            await self.play_next(ctx)
    
    @commands.command(name='queue')
    async def show_queue(self, ctx):
        """Show the current queue"""
        if not self.queue and not self.current_song:
            await ctx.send("📭 Queue is empty.")
            return
        
        embed = discord.Embed(title="🎵 Music Queue", color=discord.Color.blue())
        if self.current_song:
            embed.add_field(name="Now Playing", value=self.current_song['title'], inline=False)
        
        if self.queue:
            queue_list = "\n".join([f"{i+1}. {song['title']}" for i, song in enumerate(self.queue[:10])])
            embed.add_field(name="Up Next", value=queue_list, inline=False)
        
        await ctx.send(embed=embed)
    
    @commands.command(name='skip')
    async def skip(self, ctx):
        """Skip the current song"""
        if ctx.voice_client and ctx.voice_client.is_playing():
            ctx.voice_client.stop()
            await ctx.send("⏭️ Skipped!")
        else:
            await ctx.send("❌ Nothing is playing.")
    
    @commands.command(name='stop')
    async def stop(self, ctx):
        """Stop playing and clear queue"""
        if ctx.voice_client:
            ctx.voice_client.stop()
            self.queue.clear()
            await ctx.send("⏹️ Stopped music and cleared queue.")
        else:
            await ctx.send("❌ Bot is not playing anything.")
    
    @commands.command(name='pause')
    async def pause(self, ctx):
        """Pause the current song"""
        if ctx.voice_client and ctx.voice_client.is_playing():
            ctx.voice_client.pause()
            await ctx.send("⏸️ Paused!")
        else:
            await ctx.send("❌ Nothing is playing.")
    
    @commands.command(name='resume')
    async def resume(self, ctx):
        """Resume the current song"""
        if ctx.voice_client and ctx.voice_client.is_paused():
            ctx.voice_client.resume()
            await ctx.send("▶️ Resumed!")
        else:
            await ctx.send("❌ Nothing is paused.")
    
    @commands.command(name='leave')
    async def leave(self, ctx):
        """Leave the voice channel"""
        if ctx.voice_client:
            await ctx.voice_client.disconnect()
            self.queue.clear()
            await ctx.send("👋 Left the voice channel.")
        else:
            await ctx.send("❌ Bot is not in a voice channel.")

async def setup(bot):
    await bot.add_cog(Music(bot))