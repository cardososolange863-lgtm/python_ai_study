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
            parent.grad += self.grad * local_grad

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

w = Node(1.0)
c = Node(1.0)

z = add(w, c)
a = multiply(z, z)
# L = add(z, a)
# L.grad = 1
# L.backward_step()
a.grad = 1
a.backward_step()

print(a)
