class CircularPlaylist:
    def __init__(self, songs):
        self.songs = songs
        self.index = 0

    def __iter__(self): return self
    def __next__(self):
        song = self.songs[self.index]
        self.index = (self.index + 1) % len(self.songs)
        return song

playlist = CircularPlaylist(["Jesy Song", "Liya Song", "Vino Song"])
print("\nCircular Playlist:")
for i, song in enumerate(playlist):
    if i == 10: break
    print(song)
