class Playlist:
    #магический методы, dunder - double underscore
    def __init__(self, name, songs=None):
        self.name = name
        self.songs = songs

    def __str__(self):
        return f"<Playlist object, name: {self,name}>"

    def __len__(self):
        return len(self.songs)

    def __contains__(self, item):
        print("item in contains", item)
        return item in self.songs

    def __bool__(self):
        return len(self.songs) > 0

pop = Playlist("pop playlist", songs=["Shape of my heart", ""])
print(pop)
print(len(pop))
print("Billy Jiens" in pop)
print("Shape of my heart" in pop)
if pop:
    print("Playlist")