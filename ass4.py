import matplotlib.pyplot as plt


def f(x):
    return (x+3)** 2


def df(x):
    return 2 * (x+3)


x = input(float("Enter initial X : "))
lr = input(float("Enter learning rate : "))
steps = int(input("Enter no . of steps : "))


points = [(x, f(x))]

for i in range(steps):
    grad = df(x)
    x = x - lr * grad
    print(f"Step: {i +1} : x = {x: .4f} , f(x) = {f(x): .4f}")
    points.append((x, f(x)))


#plotting

x_vals , y_vals = zip(*points) 
plt.plot(x_vals, y_vals, 'o-', color='blue')
plt.show()