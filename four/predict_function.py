from hmac import trans_5C

train_set = [(1, 5), (2, 8), (3, 11), (4, 15)]

w = 3.0
b = 2.0
elta_list = [0.005, 0.05, 0.2]
h = 0.0001

# 损失函数 两个变量 固定w 改b 固定b 改w


def predict_result(x, y, w, b):
    return (w * x + b, y)


def center_sub_result(x, w, b, h):  # 这个计算的是 wx + b 的 中心差分
    return (((w + h) * x + b) - ((w - h) * x + b)) / (2 * h)


def change_b(w, b):
    # y = w * x + b
    db = 0
    for x, y in train_set:
        db += 2 * (w * x + b - y) / (len(train_set))
    return db


def change_w(w, b):
    # y = w * x + b
    dw = 0
    for x, y in train_set:
        dw += 2 * x * (w * x + b - y) / (len(train_set))
    return dw


def loss_sum(predict_list):
    loss = 0
    for y_hat, y in predict_list:
        loss += (y_hat - y) ** 2
    return loss / len(train_set)


def mse(train_set, w, b, h):
    loss_sum_w_1 = 0
    loss_sum_w_2 = 0
    loss_sum_b_2 = 0
    loss_sum_b_1 = 0
    for x, y in train_set:
        loss_sum_w_1 += (((w + h) * x + b) - y) ** 2
        loss_sum_w_2 += (((w - h) * x + b) - y) ** 2
        loss_sum_b_2 += ((w * x + (b + h)) - y) ** 2
        loss_sum_b_1 += ((w * x + (b - h)) - y) ** 2
    loss_sum_w_1 = loss_sum_w_1 / len(train_set)
    loss_sum_w_2 = loss_sum_w_2 / len(train_set)
    loss_sum_b_2 = loss_sum_b_2 / len(train_set)
    loss_sum_b_1 = loss_sum_b_1 / len(train_set)
    dl_dw = (loss_sum_w_1 - loss_sum_w_2) / (2 * h)
    dl_db = (loss_sum_b_2 - loss_sum_b_1) / (2 * h)
    return dl_dw, dl_db


if __name__ == "__main__":

    for elta in elta_list:
        w = 3.0
        b = 2.0
        for i in range(10):
            predict_list = []
            print(mse(train_set, w, b, h))
            for x, y in train_set:
                predict_list.append(predict_result(x, y, w, b))
            b_old = b
            w_old = w
            db = change_b(w_old, b_old)
            dw = change_w(w_old, b_old)
            b = b - elta * db
            w = w - elta * dw
            print(
                f" 第 {i} 次训练损失: {loss_sum(predict_list)}, w -> {w_old}, b -> {b_old}, dw -> {dw}, db -> {db},elta -> {elta}"
            )

