from playlist import myPlaylist
from linkedlisted_queue import Queue
from set import Set
from stack import Stack
from graph_tree import PlaylistTree

playlist = myPlaylist()
queue = Queue()
favorites = Set()
history = Stack()
playlistTree = PlaylistTree()
playlistTree.buildFromPlaylist(playlist.songs)

while True:
    print("\n========================================")
    print("        MUSIC PLAYLIST MANAGER")
    print("========================================")
    print("1.  Lihat Playlist")
    print("2.  Tambah Lagu")
    print("3.  Hapus Lagu")
    print("4.  Tambah Lagu ke Antrean")
    print("5.  Putar Lagu Berikutnya")
    print("6.  Lihat Antrean")
    print("7.  Tambah Lagu Favorit")
    print("8.  Hapus Lagu Favorit")
    print("9.  Lihat Lagu Favorit")
    print("10. Lihat Riwayat Pemutaran")
    print("11. Hapus Riwayat Terakhir")
    print("12. Lihat Struktur Playlist")
    print("0.  Keluar")
    print("========================================")

    pilihan = input("Pilih menu: ")

    # 1. Lihat Playlist
    if pilihan == "1":
        playlist.viewPlaylist()

    # 2. Tambah Lagu
    elif pilihan == "2":
        title = input("Judul lagu : ")
        artist = input("Nama artis : ")
        genre = input("Genre lagu : ")

        menit = int(input("Durasi menit : "))
        detik = int(input("Durasi detik : "))

        duration = (menit * 60) + detik

        playlist.addSong(title, artist, genre, duration)
        print("Lagu berhasil ditambahkan!")

    # 3. Hapus Lagu
    elif pilihan == "3":
        title = input("Judul lagu yang ingin dihapus: ")

        if playlist.removeSong(title):
            print("Lagu berhasil dihapus.")
        else:
            print("Lagu tidak ditemukan.")

    # 4. Tambah Lagu ke Antrean
    elif pilihan == "4":
        playlist.viewPlaylist()

        nomor = int(input("Pilih nomor lagu: "))
        song = playlist.getSong(nomor)

        if song is not None:
            queue.enqueue(song)
        else:
            print("Nomor lagu tidak ditemukan.")

    # 5. Putar Lagu Berikutnya
    elif pilihan == "5":
        song = queue.dequeue()

        if song is not None:
            history.push(song)
            print("Memutar:", song["title"])
        else:
            print("Antrean masih kosong.")

    # 6. Lihat Antrean
    elif pilihan == "6":
        queue.display()

    # 7. Tambah Lagu Favorit
    elif pilihan == "7":
        playlist.viewPlaylist()

        nomor = int(input("Pilih nomor lagu: "))
        song = playlist.getSong(nomor)

        if song is not None:
            favorites.addFavorite(song)
        else:
            print("Nomor lagu tidak ditemukan.")

    # 8. Hapus Lagu Favorit
    elif pilihan == "8":
        favorites.displayFavorite()

        title = input("Judul lagu: ")
        favorites.removeFavorite(title)

    # 9. Lihat Lagu Favorit
    elif pilihan == "9":
        favorites.displayFavorite()

    # 10. Lihat Riwayat Pemutaran
    elif pilihan == "10":
        history.displayStack()

    # 11. Hapus Riwayat Terakhir
    elif pilihan == "11":
        history.pop()

    # 12. Lihat Struktur Hierarki Playlist
    elif pilihan == "12":
        playlistTree.buildFromPlaylist(playlist.songs)
        playlistTree.display()

    # 0. Keluar
    elif pilihan == "0":
        print("Terima kasih telah menggunakan Music Playlist Manager!")
        break

    else:
        print("Pilihan tidak tersedia.")
