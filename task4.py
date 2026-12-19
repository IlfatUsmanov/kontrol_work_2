class Host:
	def __init__(self, host_id):
		if type(host_id) is not str or len(host_id.strip()) == 0:
			raise ValueError("Идентификатор ведущего должен быть непустой строкой.")
		self._host_id = host_id

	@property
	def host_id(self):
		return self._host_id


class Show:
	def __init__(self, show_id):
		if type(show_id) is not str or len(show_id.strip()) == 0:
			raise ValueError("Идентификатор передачи должен быть непустой строкой.")
		self._show_id = show_id
		self.__hosts = []

	@property
	def show_id(self):
		return self._show_id

	@property
	def hosts(self):
		return self.hosts

	def _add(self, host):
		if not isinstance(host, Host):
			raise ValueError("Это не ведущий.")
		self.__hosts.append(host)

	def _remove(self, host):
		if not isinstance(host, Host):
			raise ValueError("Это не ведущий.")
		self.__hosts.remove(host)


class Studio:
	def __init__(self):
		self.__registered_hosts = {}
		self.__registered_shows = {}
		self.__hosts = {}
		self.counter = 0
		self.count = {}

	def add_host(self, host):
		if not isinstance(host, Host):
			raise ValueError("Это не ведущий.")
		if host.host_id in self.__registered_hosts:
			raise ValueError("Ведущий уже зарегистрирован.")
		self.__registered_hosts[host.host_id] = host


	def add_show(self, show):
		if not isinstance(show, Show):
			raise ValueError("Это не передача.")
		if show.show_id in self.__registered_shows:
			raise ValueError("Передача уже зарегистрирована.")
		self.__registered_shows[show.show_id] = (show, self.counter)
		self.counter += 1

	def join(self, host_id, show_id):
		if type(host_id) is not str or len(host_id.strip()) == 0:
			raise ValueError("Идентификатор ведущего должен быть непустой строкой.")
		if type(show_id) is not str or len(show_id.strip()) == 0:
			raise ValueError("Идентификатор передачи должен быть непустой строкой.")

		
		for value in list(self.__hosts.values()):  #я крч хз не смог реализовать тут проверку 2-х, хотел типа добавлять в него и сверяться если есть 2 где-то то все
			if self.__hosts.get(host_id) in value:
				self.count[self.__hosts.get(host_id)] += 1
			if 2 in self.count.values():
				raise ValueError("У одной передачи может быть не более 2-х ведущих.")

		if host_id in self.__hosts:
			if host_id in self.__hosts and show_id in self.__hosts.get(host_id):
				raise ValueError("Ведущий уже зарегистрирован за передачей.")

			self.__hosts[host_id] = [show_id, *self.__hosts[host_id]]
		else:
			self.__hosts[host_id] = [show_id]

		self.__registered_shows[show_id][0]._add(self.__registered_hosts[host_id])

	def leave(self, host_id, show_id):
		if type(host_id) is not str or len(host_id.strip()) == 0:
			raise ValueError("Идентификатор ведущего должен быть непустой строкой.")
		if type(show_id) is not str or len(show_id.strip()) == 0:
			raise ValueError("Идентификатор передачи должен быть непустой строкой.")

		if show_id not in self.__hosts.get(host_id):
			raise ValueError("Ведущий не числится за этой передачей.")

		self.__hosts.get(host_id).remove(show_id)
		self.__registered_shows[show_id][0]._remove(self.__registered_hosts[host_id])

	def shows_for(self, host_id):
		if host_id not in self.__registered_hosts:
			raise ValueError("Ведущий не зарегистрирован.")
		shows = []

		for key, values in self.__hosts.items():
			if key == host_id:
				for value in values:
					shows.append(self.__registered_shows[value])
		sorted(shows, key=lambda x: x[1])
		return [show[0] for show in shows]


studio = Studio()
studio.add_host(Host("H1"))
studio.add_host(Host("H2"))
studio.add_host(Host("H3"))

morning = Show("M")
afternoon = Show("A") 
evening = Show("E")

studio.add_show(morning)
studio.add_show(evening)
studio.add_show(afternoon)

studio.join("H1", "E")
studio.join("H1", "M")

print(studio.shows_for("H1") == [morning, evening])

studio.leave("H1", "M")

print(studio.shows_for("H1") == [evening])