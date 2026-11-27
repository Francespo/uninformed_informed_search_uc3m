class Closed:
	def __init__(self):
		self._items: dict = {}

	def add(self, key, value) -> None:
		self._items[key] = value

	def contains(self, key) -> bool:
		return key in self._items

	def get(self, key, default=None):
		return self._items.get(key, default)


	def __contains__(self, key) -> bool:
		return key in self._items

	def __len__(self) -> int:
		return len(self._items)
