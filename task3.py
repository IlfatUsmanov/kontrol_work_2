class Track:
	def __init__(self, track_id, minutes):
		if type(track_id) is not str or len(track_id.strip()) == 0:
			raise ValueError("Идентификатор песни должен быть непустой строкой.")
		if type(minutes) is not int or minutes <= 0:
			raise ValueError("Длительность времени должно быть положительным целым числом.")
		self._track_id = track_id
		self.__minutes = minutes

	@property
	def minutes(self):
		return self.__minutes

	@property
	def track_id(self):
		return self._track_id


class Playlist:
	def __init__(self, limit):
		if type(limit) is not int or limit <= 0:
			raise ValueError("Лимит должен быть положительным целым числом.")
		self.__limit = limit
		self.__free_time = limit
		self.__tracks = {}

	@property
	def limit(self):
		return self.__limit

	@property
	def free_time(self):
		return self.__free_time

	def add(self, track):
		if not isinstance(track, Track):
			raise ValueError("Это не песня.")
		if track.minutes > self.__free_time:
			raise ValueError("Лимит превышен.")
		if track.track_id in self.__tracks:
			raise ValueError("Песня в плейлисте.")
		self.__free_time -= track.minutes
		self.__tracks[track.track_id] = track

	def play_next(self):
		if len(self.__tracks) == 0:
			return None
		track = self.__tracks.get(list(self.__tracks.keys())[0])
		self.__free_time += track.minutes
		return self.__tracks.pop(track.track_id)


class Radio:
	def __init__(self, limit):
		self.__playlist = Playlist(limit)

	def schedule(self, track):
		self.__playlist.add(track)

	def broadcast(self):
		return self.__playlist.play_next()

	@property
	def playlist(self):
		return self.__playlist


radio = Radio(8)
song = Track("A", 3)
radio.schedule(song)
radio.schedule(Track("B", 5))

print(radio.playlist.limit)
print(radio.playlist.free_time)
print(radio.broadcast() is song)
print(radio.playlist.free_time)