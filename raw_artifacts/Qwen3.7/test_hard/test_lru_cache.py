import unittest


# 将你的源代码类放在这里（或者通过 import 引入）
class Node(object):
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None


class LRUCache(object):
    def __init__(self, capacity):
        self.capacity = capacity
        self.mapping = dict()
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key):
        if key in self.mapping:
            node = self.mapping[key]
            self.remove(node)
            self.add(node)
            return node.value
        return -1

    def put(self, key, value):
        if key in self.mapping:
            self.remove(self.mapping[key])

        node = Node(key, value)
        if len(self.mapping) >= self.capacity:
            next_head = self.head.next
            self.remove(next_head)
            del self.mapping[next_head.key]

        self.add(node)
        self.mapping[key] = node

    def add(self, node):
        tail = self.tail.prev
        tail.next = node
        self.tail.prev = node
        node.prev = tail
        node.next = self.tail

    def remove(self, node):
        prev_node = node.prev
        prev_node.next = node.next
        node.next.prev = prev_node


class TestLRUCache(unittest.TestCase):
    def test_basic_operations(self):
        """基础测试: 验证 put 和 get 的基本功能"""
        cache = LRUCache(2)
        cache.put(1, 1)
        cache.put(2, 2)
        self.assertEqual(cache.get(1), 1)  # 返回 1
        cache.put(3, 3)  # 淘汰 key=2
        self.assertEqual(cache.get(2), -1)  # 返回 -1 (未找到)
        cache.put(4, 4)  # 淘汰 key=1 (因为3刚被put，1虽然get过但3在链表更靠后)
        self.assertEqual(cache.get(1), -1)  # 返回 -1 (未找到)
        self.assertEqual(cache.get(3), 3)  # 返回 3
        self.assertEqual(cache.get(4), 4)  # 返回 4

    def test_update_existing_key(self):
        """测试: 更新已存在的 key"""
        cache = LRUCache(2)
        cache.put(1, 1)
        cache.put(1, 10)  # 更新 key=1 的值
        self.assertEqual(cache.get(1), 10)  # 返回 10
        cache.put(2, 2)
        cache.put(
            3, 3
        )  # 此时应淘汰 key=1 (因为1在put(2,2)之后没有被访问，但等等，put(1,10)后1是最新的，put(2,2)后2是最新的，所以淘汰1)
        self.assertEqual(cache.get(1), -1)  # 返回 -1

    def test_capacity_one(self):
        """边界测试: 容量为 1 的缓存"""
        cache = LRUCache(1)
        cache.put(1, 1)
        self.assertEqual(cache.get(1), 1)
        cache.put(2, 2)  # 淘汰 key=1
        self.assertEqual(cache.get(1), -1)  # 返回 -1
        self.assertEqual(cache.get(2), 2)  # 返回 2

    def test_get_nonexistent_key(self):
        """测试: 获取不存在的 key"""
        cache = LRUCache(2)
        self.assertEqual(cache.get(99), -1)

    def test_continuous_eviction(self):
        """测试: 连续触发淘汰机制"""
        cache = LRUCache(3)
        cache.put(1, 1)
        cache.put(2, 2)
        cache.put(3, 3)
        cache.put(4, 4)  # 淘汰 1
        cache.put(5, 5)  # 淘汰 2
        self.assertEqual(cache.get(1), -1)
        self.assertEqual(cache.get(2), -1)
        self.assertEqual(cache.get(3), 3)
        self.assertEqual(cache.get(4), 4)
        self.assertEqual(cache.get(5), 5)


if __name__ == "__main__":
    unittest.main()
