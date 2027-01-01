"""dfs module."""


class Node:
    def __init__(self, name):
        self.parents = []
        self.is_check = 0
        self.name = name

look_parent = []
def dfs_node(a):
    ### 先看传入 的 节点的parent 有没有 元素 如果有的话 就一直去遍历 直到 没有 然后回退到上一级去看 parents 中有没有别的
    while True:
        if len(a.parents) != 0:
            a.is_check = 1
            look_parent.append((a.name,a.is_check))
            # dfs_node(a.parents[0])  ### 现在 遍历不到其他节点的关键问题是在这里， 现在这里只取了第一个 所以 我们应该改为for
            for item in a.parents:
                if len(item.parents) != 0:
                    if(item.name,1) not in look_parent:
                        item.is_check = 1
                        dfs_node(item)
                else:
                    if(item.name,1) not in look_parent:
                        item.is_check = 1
                        look_parent.append((item.name,item.is_check))

        return

if __name__ == '__main__':
    L = Node("L")
    a = Node("a")
    z = Node("z")
    w = Node("w")
    c = Node("c")
    L.parents.append(a)
    L.parents.append(z)
    a.parents.append(z)
    z.parents.append(w)
    z.parents.append(c)
    dfs_node(L)
    print(look_parent)
