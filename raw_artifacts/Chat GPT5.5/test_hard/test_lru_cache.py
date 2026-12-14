class Node(object):

    def __init__(self, key, value):

        self.key = key
        self.value = value
        self.next = None
        self.prev = None



class LRUCache(object):

    def __init__(self, capacity):

        self.capacity = capacity
        self.mapping = {}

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

            self.remove(
                self.mapping[key]
            )


        node = Node(
            key,
            value
        )


        if len(self.mapping) >= self.capacity:

            next_head = self.head.next

            self.remove(
                next_head
            )

            del self.mapping[
                next_head.key
            ]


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




# ==========================
# 测试代码
# ==========================

def test_lru_cache():


    test_cases = [


        # Example 1
        {
            "capacity": 2,

            "operations": [
                ("put", 1, 1),
                ("put", 2, 2),
                ("get", 1),
                ("put", 3, 3),
                ("get", 2),
                ("put", 4, 4),
                ("get", 1),
                ("get", 3),
                ("get", 4)
            ],

            "expected": [
                None,
                None,
                1,
                None,
                -1,
                None,
                -1,
                3,
                4
            ]
        },



        # 容量为1
        {
            "capacity": 1,

            "operations": [
                ("put", 1, 10),
                ("get", 1),
                ("put", 2, 20),
                ("get", 1),
                ("get", 2)
            ],

            "expected": [
                None,
                10,
                None,
                -1,
                20
            ]
        },



        # 更新已有key
        {
            "capacity": 2,

            "operations": [
                ("put", 1, 1),
                ("put", 2, 2),
                ("put", 1, 10),
                ("get", 1),
                ("get", 2)
            ],

            "expected": [
                None,
                None,
                None,
                10,
                2
            ]
        },



        # 获取不存在key
        {
            "capacity": 3,

            "operations": [
                ("get", 100),
                ("put", 1, 5),
                ("get", 2)
            ],

            "expected": [
                -1,
                None,
                -1
            ]
        },



        # 测试访问改变LRU顺序
        {
            "capacity": 3,

            "operations": [
                ("put", 1, 1),
                ("put", 2, 2),
                ("put", 3, 3),
                ("get", 1),
                ("put", 4, 4),
                ("get", 2),
                ("get", 3),
                ("get", 4)
            ],

            "expected": [
                None,
                None,
                None,
                1,
                None,
                -1,
                3,
                4
            ]
        },



        # 连续淘汰
        {
            "capacity": 2,

            "operations": [
                ("put", 1, 1),
                ("put", 2, 2),
                ("put", 3, 3),
                ("put", 4, 4),
                ("get", 1),
                ("get", 2),
                ("get", 3),
                ("get", 4)
            ],

            "expected": [
                None,
                None,
                None,
                None,
                -1,
                -1,
                3,
                4
            ]
        }
    ]



    for case in test_cases:


        cache = LRUCache(
            case["capacity"]
        )


        results = []


        for operation in case["operations"]:


            if operation[0] == "put":

                _, key, value = operation

                result = cache.put(
                    key,
                    value
                )


                results.append(
                    result
                )


            else:

                _, key = operation

                result = cache.get(
                    key
                )

                results.append(
                    result
                )



        print(
            "Capacity:",
            case["capacity"]
        )

        print(
            "Output:",
            results
        )

        print(
            "Expected:",
            case["expected"]
        )

        print("------------------------")


        assert results == case["expected"], (

            f"Test failed!\n"
            f"Capacity={case['capacity']}\n"
            f"Expected={case['expected']}\n"
            f"Got={results}"

        )


    print(
        "All LRUCache tests passed!"
    )



# ==========================
# 运行测试
# ==========================

if __name__ == "__main__":

    test_lru_cache()