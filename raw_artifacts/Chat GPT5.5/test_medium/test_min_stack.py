from typing import List, Optional
import random



# =================================================
# MinStack
# =================================================

class MinStack:

    def __init__(self):

        self.stack: List[int] = []

        self.min_stack: List[int] = []


    def push(self, val: int) -> None:

        self.stack.append(val)


        if not self.min_stack or val <= self.min_stack[-1]:

            self.min_stack.append(val)



    def pop(self) -> None:

        if not self.stack:

            return


        popped = self.stack.pop()


        if self.min_stack and popped == self.min_stack[-1]:

            self.min_stack.pop()



    def top(self) -> int:

        return self.stack[-1]



    def getMin(self) -> int:

        return self.min_stack[-1]





# =================================================
# MinStack Optimized
# =================================================

class MinStackOptimized:


    def __init__(self):

        self.stack = []

        self.min_val = None



    def push(self, val: int) -> None:


        if not self.stack:

            self.stack.append(val)

            self.min_val = val


        else:

            if val < self.min_val:

                self.stack.append(
                    2 * val - self.min_val
                )

                self.min_val = val


            else:

                self.stack.append(val)




    def pop(self) -> None:


        if not self.stack:

            return


        top = self.stack.pop()


        if self.min_val is not None and top < self.min_val:

            self.min_val = (
                2 * self.min_val - top
            )


        if not self.stack:

            self.min_val = None





    def top(self) -> int:


        top = self.stack[-1]


        if top < self.min_val:

            return self.min_val


        return top





    def getMin(self) -> int:

        return self.min_val





# =================================================
# MinStack Tuples
# =================================================


class MinStackTuples:


    def __init__(self):

        self.stack = []



    def push(self, val: int) -> None:


        current_min = val


        if self.stack:

            current_min = min(
                val,
                self.stack[-1][1]
            )


        self.stack.append(
            (val,current_min)
        )



    def pop(self) -> None:

        self.stack.pop()



    def top(self) -> int:

        return self.stack[-1][0]



    def getMin(self) -> int:

        return self.stack[-1][1]





# =================================================
# Example Test
# =================================================


def test_example(stack_class):


    stack = stack_class()


    stack.push(-2)

    stack.push(0)

    stack.push(-3)


    assert stack.getMin() == -3


    stack.pop()


    assert stack.top() == 0


    assert stack.getMin() == -2



    print(
        stack_class.__name__,
        "example passed"
    )





# =================================================
# Edge Cases
# =================================================


def test_edge_cases(stack_class):


    stack = stack_class()



    # 相同最小值

    stack.push(5)

    stack.push(3)

    stack.push(3)

    stack.push(7)


    assert stack.getMin() == 3


    stack.pop()

    assert stack.getMin() == 3


    stack.pop()

    assert stack.getMin() == 3



    # 负数

    stack.push(-10)

    assert stack.getMin() == -10



    # 大整数

    stack.push(2**31-1)

    assert stack.top() == 2**31-1



    print(
        stack_class.__name__,
        "edge passed"
    )





# =================================================
# Random Stress Test
# =================================================


def random_test(stack_class):


    stack = stack_class()


    normal_stack = []



    for _ in range(30000):


        operation = random.choice(
            [
                "push",
                "pop",
                "top",
                "getMin"
            ]
        )



        # 防止空栈非法操作

        if not normal_stack:

            operation = "push"




        if operation == "push":


            val = random.randint(
                -10000,
                10000
            )


            stack.push(val)

            normal_stack.append(val)




        elif operation == "pop":


            stack.pop()

            normal_stack.pop()




        elif operation == "top":


            assert stack.top() == normal_stack[-1]




        elif operation == "getMin":


            assert (
                stack.getMin()
                ==
                min(normal_stack)
            )




    print(
        stack_class.__name__,
        "random passed"
    )





# =================================================
# Compare All Implementations
# =================================================


def compare_all():


    implementations = [

        MinStack,

        MinStackOptimized,

        MinStackTuples

    ]



    for cls in implementations:


        test_example(cls)

        test_edge_cases(cls)

        random_test(cls)




    print(
        "\n============================"
    )

    print(
        "All MinStack tests passed!"
    )

    print(
        "============================"
    )





# =================================================
# Main
# =================================================


if __name__ == "__main__":

    compare_all()