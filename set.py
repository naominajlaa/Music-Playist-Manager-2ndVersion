class FavoriteSongs:
    # Mengelola daftar judul lagu favorit m
    def __init__(self):
        self.favorites = set()

    # Menambahkan judul lagu dari data lagu jika belum ada di daftar.
    def addFavorite(self, song):
        title = song["title"]

        # Perbandingan tanpa membedakan huruf besar dan kecil.
        if title.lower() in {
            item.lower() for item in self.favorites
        }:
            print("Lagu sudah ada di daftar favorit.")
        else:
            self.favorites.add(title)
            print("Lagu berhasil ditambahkan ke favorit.")

    # Menghapus lagu berdasarkan judul tanpa membedakan kapitalisasi.
    def removeFavorite(self, title):
        for favorite in self.favorites:
            if favorite.lower() == title.lower():
                self.favorites.remove(favorite)
                print("Lagu berhasil dihapus dari favorit.")
                return

        print("Lagu tidak ditemukan di daftar favorit.")

    # Menampilkan lagu favorit secara alfabetis beserta jumlahnya.
    def displayFavorite(self):
        print("\n========== FAVORITE SONGS ==========")

        if not self.favorites:
            print("Belum ada lagu favorit.")
            return

        for nomor, title in enumerate(
            sorted(self.favorites), start=1
        ):
            print(f"{nomor}. {title}")

        print("------------------------------------")
        print(f"Total lagu favorit: {len(self.favorites)}")