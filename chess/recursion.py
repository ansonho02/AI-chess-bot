#fibonacci sequence
def fib_rec(x):
    if x == 0 or x == 1:
        return 1
    return fib_rec(x-1) + fib_rec(x-2)

#sum(10) -> 1 + 2 + 3 + 4 + 5 + 6...
def sum_rec(x):
    if x <= 1:
        return 1
    return sum_rec(x-1) + x

#factorial(5) -> 5 * 4 * 3 * 2 * 1
def factorial(x):
    if x <= 1:
        return 1
    return factorial(x-1) * x

# power(x, n) -> x^n power(3, 4) = 3^4 = 81
def power(x, n):
    if n <= 0:
        return 1
    return x * power(x,n-1)

def sum_of_all_list(sum_of_lists):
    if not sum_of_lists:
        return 0

    if isinstance(sum_of_lists[0],int):
        return sum_of_lists[0] + sum_of_all_list(sum_of_lists[1:])
    else:
        return sum_of_all_list(sum_of_lists[0]) + sum_of_all_list(sum_of_lists[1:])

# HW - bubble sort recursion
def bubble_sort_loop(a):
    count = 0
    sort = False
    while not sort:
        count = 0
        for index in range(len(a)-1):
            if a[index] > a[index+1]:
                a[index], a[index+1] = a[index+1], a[index]
                count += 1
        if count == 0:
            sort = True

    return a

def bubble_sort_rec(x, a=None):
    if a is None:
        a = len(x)
    if a == 1:
        return x

    for i in range(a - 1):
        if x[i] > x[i + 1]:
            x[i], x[i + 1] = x[i + 1], x[i]

    return bubble_sort_rec(x,a-1)

if __name__ == "__main__":
    print(factorial(9))