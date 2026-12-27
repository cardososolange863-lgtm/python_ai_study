# 第三期作业
train_set = [
    (1, 5),
    (2, 8),
    (3, 11),
    (4, 15)
]

w = 3
b = 0.0
elta = 0.25

def predict_function(w, b):
    predict_list = []
    for x, y in train_set:
        prediction = w * x + b
        predict_list.append((y, prediction))
    return predict_list # 装的是预测值 与 真实值

def loss_function(predict_list):
    loss = 0.0
    for y, y_hat in predict_list:
        loss += (y_hat - y) ** 2  # y_hat = w * x + b -> loss(b) = ( w * x + b - y) ^ 2 --> d(loss(b)) / db = 2 * ( w * x + b -y)
    return loss / len(train_set)  #MSE

def argmin_b(w , b):
    b_loss = 0.0
    for x, y in train_set:
        b_loss += elta * 2 * (w * x + b - y)
    return b - (b_loss / len(train_set))

if __name__ == '__main__':

    for i in range(10):  # 训练十次 去找最优解
        predict_list = predict_function(w, b)
        loss = loss_function(predict_list)
        b = argmin_b(w,b)
        print(predict_list)
        print(f"{b} -> {loss}")
