class FavoriteSongs:
    def __init__(self):
        self.favorites = set()

    # Menambahkan lagu ke favorit
    def addFavorite(self, songID):
        if songID in self.favorites:
            print("Lagu sudah ada di favorit!")
        else:
            self.favorites.add(songID)
            print("Lagu berhasil ditambahkan ke favorit!")

    # Menghapus lagu dari favorit
    def removeFavorite(self, songID):
        if songID in self.favorites:
            self.favorites.remove(songID)
            print("Lagu berhasil dihapus dari favorit!")
        else:
            print("Lagu tidak ditemukan!")

    # Menampilkan lagu favorit
    def displayFavorite(self):
        print("\n=== FAVORITE SONGS ===")

        if len(self.favorites) == 0:
            print("Belum ada lagu favorit.")
        else:
            for songID in self.favorites:
                print("ID Lagu:", songID)

        print("======================")