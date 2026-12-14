from lru_cache import LRUCache, Node

def test_node_methods():
    node = Node(1, 2)
    assert node.key == 1
    assert node.value == 2
    assert node.next is None
    assert node.prev is None

def test_lrucache_init():
    cache = LRUCache(2)
    assert cache.capacity == 2
    assert cache.mapping == {}
    assert cache.head is not None
    assert cache.tail is not None
    assert cache.head.next == cache.tail
    assert cache.tail.prev == cache.head

def test_lrucache_get_nonexistent_key():
    cache = LRUCache(2)
    node1 = Node(1, 2)
    node2 = Node(2, 3)
    cache.mapping[1] = node1
    cache.mapping[2] = node2
    assert cache.get(3) == -1

def test_lrucache_get_existent_key():
    cache = LRUCache(2)
    node1 = Node(1, 2)
    node2 = Node(2, 3)
    cache.mapping[1] = node1
    cache.mapping[2] = node2
    cache.remove(node1)
    cache.add(node1)
    assert cache.get(1) == 2

def test_lrucache_put_new_key():
    cache = LRUCache(2)
    cache.put(1, 2)
    assert cache.get(1) == 2
    assert cache.get(2) == -1

def test_lrucache_put_existent_key():
    cache = LRUCache(2)
    cache.put(1, 2)
    cache.put(1, 3)
    assert cache.get(1) == 3

def test_lrucache_evict():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(3, 3)
    assert cache.get(1) == -1  # Key 1 should be evicted

def test_lrucache_add_node():
    cache = LRUCache(2)
    node = Node(1, 2)
    cache.add(node)
    assert cache.tail.prev.value == 2
    assert cache.tail.prev.key == 1

def test_lrucache_remove_node():
    cache = LRUCache(2)
    node1 = Node(1, 1)
    node2 = Node(2, 2)
    cache.mapping[1] = node1
    cache.mapping[2] = node2
    cache.remove(node1)
    assert node1.next is None
    assert node1.prev is None
    assert cache.tail.prev.value == 2