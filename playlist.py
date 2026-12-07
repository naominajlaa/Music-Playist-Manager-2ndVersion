class myPlaylist:
    #Array (list): menyimpan semua data lagu dalam playlist.
    def __init__(self):
        self.songs = []
        self.loadData()

    def loadData(self):
        try:
            with open("playlist.txt", "r", encoding="utf-8") as file:
                for line in file:
                    data = line.strip().split("|")

                    if len(data) == 3:
                        song = {
                            "title": data[0],
                            "artist": data[1],
                            "duration": int(data[2])
                        }
                        self.songs.append(song)
        except FileNotFoundError:
            with open("playlist.txt", "w", encoding="utf-8"):
                pass
    def convertSecondsToMinutes(self, seconds):
            minutes = seconds // 60
            remaining_seconds = seconds % 60
            return f"{minutes:02d}:{remaining_seconds:02d}"

    def addSong(self, song, artist, duration):
        song_data = {
            'title': song,
            'artist': artist,
            'duration': duration
        }
           # Menambahkan data lagu ke array/list.
        self.songs.append(song_data)

    def removeSong(self, song):
        for i, song_data in enumerate(self.songs):
            if song_data['title'].lower() == song.lower():
                del self.songs[i]
                return True
        return False

    def viewPlaylist(self):
        print("\n===== MY PLAYLIST =====")
        for i, song_data in enumerate(self.songs, start=1):
            print(f"{i}. {song_data['title']} - {song_data['artist']} - {self.convertSecondsToMinutes(song_data['duration'])}")