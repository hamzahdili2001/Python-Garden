

def countdown(n):
    if (n > 0):
        countdown(n - 1)
        print("Day", n)


def ft_count_harvest_recursive():
    countdown(int(input("Days until harvest: ")))
    print("Harvest time!")
