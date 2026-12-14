class TreeNode:
    def __init__(self, name):
        self.name = name
        self.children = []  # Daftar node yang berada satu tingkat di bawah node ini.

    def addChild(self, name):
        # Membuat node anak, menyimpannya, lalu mengembalikannya untuk dipakai lagi.
        child = TreeNode(name)
        self.children.append(child)
        return child


class PlaylistTree:
    def __init__(self, rootName="Playlist"):
        self.root = TreeNode(rootName)  # Node paling atas pada hierarki playlist.

    def buildFromPlaylist(self, songs):
        self.root = TreeNode("Playlist")  # Bangun ulang agar sesuai data playlist terbaru.
        genreNodes = {}  # Menyimpan node genre supaya lagu sejenis dikelompokkan bersama.

        for song in songs:
            genre = song["genre"].strip() or "Lainnya"
            title = song["title"].strip()

            # Buat node genre jika belum ada di bawah root Playlist.
            if genre not in genreNodes:
                genreNodes[genre] = self.root.addChild(genre)

            # Judul lagu menjadi node anak dari genre yang sesuai.
            genreNodes[genre].addChild(title)

    def display(self):
        print("\n========== STRUKTUR HIERARKI ==========")

        # Berhenti lebih awal jika belum ada genre atau lagu untuk ditampilkan.
        if not self.root.children:
            print("Playlist masih kosong.")
            print("=======================================")
            return

        print(f"{self.root.name}")
        self._displayNode(self.root, "")
        print("=======================================")

    def _displayNode(self, node, prefix):
        # Tampilkan semua anak secara rekursif dengan indentasi sesuai tingkatnya.
        for index, child in enumerate(node.children):
            isLast = index == len(node.children) - 1
            # Bentuk konektor berbeda untuk anak terakhir agar cabang pohon terlihat rapi.
            connector = "+-- " if isLast else "|-- "
            print(f"{prefix}{connector}{child.name}")

            # Pertahankan garis vertikal hanya jika masih ada saudara di tingkat ini.
            childPrefix = prefix + ("    " if isLast else "|   ")
            self._displayNode(child, childPrefix)
