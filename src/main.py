

def hello_world():
    return "Hello World!"

def sum_nums(num1, num2):
    try:
        return num1 + num2
    except TypeError:
        print("sum func has contain only numbers as argument")

if __name__ == "__main__":
    print(hello_world())
    print(sum_nums(1, 2))