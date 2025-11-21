import unittest
from src.cogs.music import MusicCog

class TestMusicCog(unittest.TestCase):
    def setUp(self):
        self.music_cog = MusicCog()

    def test_play_song(self):
        # Test the play_song method
        result = self.music_cog.play_song("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
        self.assertTrue(result)

    def test_pause_song(self):
        # Test the pause_song method
        self.music_cog.play_song("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
        result = self.music_cog.pause_song()
        self.assertTrue(result)

    def test_skip_song(self):
        # Test the skip_song method
        self.music_cog.play_song("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
        result = self.music_cog.skip_song()
        self.assertTrue(result)

    def test_stop_song(self):
        # Test the stop_song method
        self.music_cog.play_song("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
        result = self.music_cog.stop_song()
        self.assertTrue(result)

if __name__ == '__main__':
    unittest.main()