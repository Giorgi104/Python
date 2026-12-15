def count_calls(func):
    calls = 0

    def wrapper(*args):
        nonlocal calls
        res= func(*args)
        calls += 1

        return f'function has been called for {calls} times',res
    return wrapper


@count_calls
def transaction(balance,bill):
    return f"you have {balance - bill} dollars left"

print(transaction(100,49))
print(transaction(150,99))
print(transaction(80,100))