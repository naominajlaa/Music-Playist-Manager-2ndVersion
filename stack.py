class Stack:
    def __init__(self):
        self.history = []

    # Menambahkan riwayat lagu
    def push(self, song):
        self.history.append(song)
        print("Lagu masuk ke riwayat!")

    # Menghapus riwayat terakhir
    def pop(self):
        if self.isEmpty():
            print("Riwayat masih kosong!")
            return None

        return self.history.pop()

    # Melihat riwayat teratas
    def peek(self):
        if self.isEmpty():
            print("Riwayat masih kosong!")
            return None

        return self.history[-1]

    # Mengecek Stack kosong
    def isEmpty(self):
        return len(self.history) == 0

   # Menampilkan riwayat lagu
    def display(self):
        print("\n=== RIWAYAT LAGU ===")

        if self.isEmpty():
            print("Riwayat masih kosong.")
            return

        nomor = 1

        for i in range(len(self.history) - 1, -1, -1):
            song = self.history[i]

            menit = song["duration"] // 60
            detik = song["duration"] % 60

            print(f"{nomor}. {song['title']} - {song['artist']} ({menit:02d}:{detik:02d})")

            nomor += 1

        print("====================")
        print(f"Total lagu: {nomor - 1}")
