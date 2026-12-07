# Class Node untuk Linked List
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Class Queue menggunakan Linked List
class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    # Mengecek apakah Queue kosong
    def isEmpty(self):
        return self.front is None

    # Menambahkan lagu ke antrean
    def enqueue(self, song):
        nodeBaru = Node(song)

        if self.isEmpty():
            self.front = nodeBaru
            self.rear = nodeBaru
        else:
            self.rear.next = nodeBaru
            self.rear = nodeBaru

        print("Lagu berhasil ditambahkan ke antrean!")

    # Menghapus lagu dari antrean
    def dequeue(self):
        if self.isEmpty():
            raise IndexError("Queue masih kosong")

        song = self.front.data
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        return song

   # Menampilkan antrean lagu
    def display(self):
        current = self.front
        nomor = 1

        print("\n=== ANTREAN LAGU ===")

        if self.isEmpty():
            print("Antrean masih kosong.")
            return

        while current is not None:
            song = current.data

            menit = song["duration"] // 60
            detik = song["duration"] % 60

            print(f"{nomor}. {song['title']} - {song['artist']} ({menit:02d}:{detik:02d})")

            current = current.next
            nomor += 1

        print("====================")
        print(f"Total lagu: {nomor - 1}")