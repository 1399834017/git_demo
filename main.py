def say_hello(name: str):
    print(f"Hello, {name}!")
    print("Nice to meet you!")  # 新增一行

def say_goodbye(name: str):
    print(f"Goodbye, {name}!")


if __name__ == "__main__":
    say_hello("Git Demo")
    say_goodbye("Git Demo")