x = [[1, 2, 3, 4], [2, 3, 5, 6], [1, 1, 1, 1]]
x_all = []
for x_i in x:
    for x_j in x_i:
        x_all.append(x_j)
x_t = []
x_t_sub = []
for j in range(4):
    x_t_sub.clear()
    for i in range(3):
        x_t_sub.append(x_all[i * 4 + j])
    x_t.append(x_t_sub)

print(x_t)