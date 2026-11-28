import os
import time
from song import Song

class Library:
    """
    A class to manage a collection of songs.
    """

    def __init__(self, songs_dir: str, songs_ext: str):
        self.songs_dir = songs_dir
        self.songs_ext = songs_ext.lstrip(".")
        self.songs = self.load_songs()
        self.song_idx = -1

    def load_songs(self):
        """
        Load all songs from the specified directory with the given extension.
        """
        songs = []
        suffix = f".{self.songs_ext}"
        for filename in sorted(os.listdir(self.songs_dir)):
            if filename.endswith(suffix):
                song_path = f"{self.songs_dir}/{filename}"
                songs.append(Song(song_path))
        return songs

    def curr_song(self):
        """
        Get the current song in the library, or None if none is selected.
        """
        if self.song_idx < 0 or self.song_idx >= len(self.songs):
            return None
        return self.songs[self.song_idx]

    def next_song(self):
        """
        Advance to the next song in the library, cycling back to the start.
        """
        if not self.songs:
            raise ValueError("No songs available in the library.")
        self.song_idx = (self.song_idx + 1) % len(self.songs)
        return self.songs[self.song_idx]

    def stop(self):
        """
        Clear the active song selection.
        """
        self.song_idx = -1

    def play(self, motor):
        """
        Play the selected song using the provided motor.
        """
        song = self.curr_song() or self.next_song()
        t0 = time.ticks_ms()
        for i, level in enumerate(song.frames):
            pct = 100 if level > 100 else level
            motor.set(pct)
            target_ms = (i + 1) * song.frame_ms
            while time.ticks_diff(time.ticks_ms(), t0) < target_ms:
                time.sleep_ms(1)
        motor.set(0)