"""autof module."""

class Node:
    def __init__(self, data, name):
        self.data = data
        self.grad = 0.0
        self.parents = []
        self.is_check = 0
        self.name = name

    def backward_step(self):
        for parent,local_grad in self.parents :
            parent.grad += local_grad * self.grad

    def topological_sort(self, look_parent):
        if self.is_check == 1:
            return
        self.is_check = 1
        for item, item_grad in self.parents:
            item.topological_sort(look_parent)
        look_parent.append((self, self.name,self.is_check))
        return look_parent

    def backward(self):
        look_parent = []
        self.clear_rubbish()

        # 这里应该 有 self.grad = 1 因为 是最外层调用这个方法 也就是 自己 对自己求导
        self.grad = 1

        look_parent_function = self.topological_sort(look_parent)
        look_parent_function = reversed(look_parent_function)
        for node,name, check in look_parent_function:  # 有问题
            node.backward_step()

    def clear_rubbish(self):
        # 由于有残余 会影响到之后的反向传播的计算 所以执行一下
        # 晴空 look_parent    以及 梯度  is_check
        # 那么 可以沿着look_parent
        self.grad = 0
        self.is_check = 0
        if len(self.parents) > 0:
            for parent_node, parent_node_data in self.parents:
                parent_node.grad = 0
                parent_node.is_check = 0
                parent_node.clear_rubbish()

def add(x, y):
    add_node = Node(x.data + y.data, x.name + y.name)
    add_node.parents.append((x, 1))
    add_node.parents.append((y, 1))
    return add_node


def multiply(x, y):
    mul_node = Node(x.data * y.data, x.name + y.name)
    mul_node.parents.append((x, y.data))
    mul_node.parents.append((y, x.data))
    return mul_node


w = Node(3.0, "w")
c = Node(-1.0, "c")

z = add(w, c)
a = multiply(z, z)
b = multiply(z, w)

p = add(a, b)
q = multiply(a, c)

r = multiply(p, q)
L = add(z, r)

L.backward()
print(w.grad, c.grad)

L.backward()
print(w.grad, c.grad)


x = Node(2.0, "x")
y = multiply(x, x)
print(w.grad)
y.backward()

print(w.grad)
