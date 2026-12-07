class myPlaylist:
    def __init__(self, filename="playlist.txt"):
        self.filename = filename
        self.songs = []
        self.loadData()

    def loadData(self):
        self.songs = []

        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                for line in file:
                    data = line.strip().split("|")

                    try:
                        if len(data) == 4:
                            self.songs.append({
                                "title": data[0],
                                "artist": data[1],
                                "genre": data[2],
                                "duration": int(data[3])
                            })

                        elif len(data) == 3:
                            self.songs.append({
                                "title": data[0],
                                "artist": data[1],
                                "genre": "Lainnya",
                                "duration": int(data[2])
                            })

                    except ValueError:
                        continue

        except FileNotFoundError:
            open(self.filename, "w", encoding="utf-8").close()

    def saveData(self):
        with open(self.filename, "w", encoding="utf-8") as file:
            for song in self.songs:
                file.write(
                    f"{song['title']}|{song['artist']}|"
                    f"{song['genre']}|{song['duration']}\n"
                )

    def convertSecondsToMinutes(self, seconds):
        minutes = seconds // 60
        remaining_seconds = seconds % 60

        return f"{minutes:02d}:{remaining_seconds:02d}"

    def addSong(self, title, artist, genre, duration):
        song_data = {
            "title": title,
            "artist": artist,
            "genre": genre,
            "duration": duration
        }

        self.songs.append(song_data)
        self.saveData()

    def removeSong(self, title):
        for i, song in enumerate(self.songs):
            if song["title"].lower() == title.lower():
                del self.songs[i]
                self.saveData()
                return True

        return False

    def viewPlaylist(self):
        print("\n========== MY PLAYLIST ==========")

        if not self.songs:
            print("Playlist masih kosong.")
            return

        for i, song in enumerate(self.songs, start=1):
            duration = self.convertSecondsToMinutes(
                song["duration"]
            )

            print(f"{i}. {song['title']}")
            print(f"   Artis  : {song['artist']}")
            print(f"   Genre  : {song['genre']}")
            print(f"   Durasi : {duration}")

        print("---------------------------------")
        print(f"Total lagu: {len(self.songs)}")

    def getSong(self, number):
        if 1 <= number <= len(self.songs):
            return self.songs[number - 1]

        return None