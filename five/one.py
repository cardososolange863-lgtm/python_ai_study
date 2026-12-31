# data ： 前向传播计算得到的值
# grad ： 最终损失对当前节点的梯度
# parents : 当前节点直接依赖的节点 以及对应的局部导数

class Node:
    def __init__(self, data):
        self.data = data
        self.grad = 0.0
        self.parents = []

    def backward_step(self):  # 实现反向传播
        for parent, local_grad in self.parents:
            return parent * local_grad


def add(x, y):
    add_node = Node(x.data + y.data)
    add_node.parents.append((x, 1))
    add_node.parents.append((y, 1))
    return add_node


def multiply(x, y):
    mul_node = Node(x.data * y.data)
    mul_node.parents.append((x, y.data))
    mul_node.parents.append((y, x.data))
    return mul_node


x = Node(3.0)
y = multiply(x, x)
print(y.data)
