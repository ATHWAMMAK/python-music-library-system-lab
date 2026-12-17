class Song:
    """Represents a song and tracks library-wide statistics via class attributes."""

    # Class attributes: shared across all Song instances
    count = 0
    genres = []
    artists = []
    genre_count = {}
    artist_count = {}
    # Keep the README's plural spelling available as an alias.
    artists_count = artist_count

    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre

        # Update the global tracking each time a song is created
        cls = type(self)
        cls.add_song_to_count()
        cls.add_to_genres(genre)
        cls.add_to_artists(artist)
        cls.add_to_genre_count(genre)
        cls.add_to_artists_count(artist)

    @classmethod
    def add_song_to_count(cls):
        """Increment the total number of songs by one."""
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        """Add a genre to the genres list if it isn't already there."""
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        """Add an artist to the artists list if it isn't already there."""
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        """Increment the song count for a genre, starting at 1 for new genres."""
        cls.genre_count[genre] = cls.genre_count.get(genre, 0) + 1

    @classmethod
    def add_to_artists_count(cls, artist):
        """Increment the song count for an artist, starting at 1 for new artists."""
        cls.artist_count[artist] = cls.artist_count.get(artist, 0) + 1
