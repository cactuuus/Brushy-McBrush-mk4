class Song:
    """
    A class to represent a song.
    """
    def __init__(self, path: str):
        with open(path, "rb") as f:
            header = f.read(1)
            if not header:
                raise ValueError(f"Empty song file: {path}")
            self.fps = header[0]
            if self.fps <= 0:
                raise ValueError(f"Invalid FPS ({self.fps}) in {path}")
            self.frames = f.read()
        self.frame_ms = 1000 // self.fps

    def __len__(self) -> int:
        return len(self.frames)