"""
Browser Page Cache using an LRU Cache

A browser keeps a limited number of recently visited pages.
Revisiting a cached page is instant (HIT). When the cache is full,
the least recently used page is removed to make place.

Data structure: Hashmap (dict) + Doubly linked list
  - dict:        url -> node                 (O(1) lookup)
  - linked list: ordered by recent use       (O(1) move / remove)
    front (after head) = most recently used
    back  (before tail) = least recently used

Time complexity: get() and put() are both O(1)
Space complexity: O(capacity)
"""

import webbrowser


class Node:
    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.map = {}                 # key -> Node

        # Dummy head and tail so we never handle empty-list edge cases
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        """Unlink a node from the list."""
        node.prev.next = node.next
        node.next.prev = node.prev

    def _add_to_front(self, node):
        """Insert a node right after head (most recently used position)."""
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node

    def get(self, key):
        if key not in self.map:
            return None
        node = self.map[key]
        self._remove(node)            # move to front = mark as recently used
        self._add_to_front(node)
        return node.value

    def put(self, key, value) -> None:
        if key in self.map:
            node = self.map[key]
            node.value = value
            self._remove(node)
            self._add_to_front(node)
            return

        if len(self.map) >= self.capacity:
            lru = self.tail.prev      # least recently used node
            self._remove(lru)
            del self.map[lru.key]

        node = Node(key, value)
        self.map[key] = node
        self._add_to_front(node)

    def items_lru_to_mru(self):
        """Return keys from least recently used to most recently used."""
        keys = []
        node = self.tail.prev
        while node != self.head:
            keys.append(node.key)
            node = node.prev
        return keys


def get_capacity():
    while True:
        try:
            capacity = int(input("Enter cache capacity (number of pages to keep): "))
            if capacity > 0:
                return capacity
            print("Capacity must be at least 1.")
        except ValueError:
            print("Please enter a number.")


def main():
    print("----Browser Page Cache (LRU)----")
    print("Recently visited pages load instantly from the cache")
    print("When the cache is full, the least recently used page is removed\n")

    cache = LRUCache(get_capacity())
    hits = 0
    misses = 0

    while True:
        print("\n1. Visit a page")
        print("2. Show cached pages")
        print("3. Show stats")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            url = input("Enter page name/URL: ").strip()
            if not url:
                print("Page name cannot be empty.")
                continue
            if not url.startswith(("http://", "https://")):
                url = "https://" + url

            content = cache.get(url)
            if content is not None:
                hits += 1
                print(f"Cache HIT: loaded '{url}' instantly from cache.")
            else:
                misses += 1
                print(f"Cache MISS: fetching '{url}' from the server...")
                webbrowser.open(url)
                cache.put(url, f"content of {url}")

        elif choice == "2":
            pages = cache.items_lru_to_mru()
            if pages:
                print("Cached pages (least recent -> most recent):")
                for i, page in enumerate(pages, 1):
                    print(f"  {i}. {page}")
            else:
                print("Cache is empty.")

        elif choice == "3":
            total = hits + misses
            rate = (hits / total * 100) if total else 0
            print(f"Hits: {hits} | Misses: {misses} | Hit rate: {rate:.1f}%")

        elif choice == "4":
            print("Exit")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()