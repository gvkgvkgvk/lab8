def fact(n: int) -> int:
    if not isinstance(n, int) or isinstance(n, bool) or n< 0:
        raise ValueError("wrong number")
    result = 1
    for i in range(2, n+1):
        result *= i
    return result

def fibonacci(n: int) -> int:
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("wrong number")
    if n == 0:
        return 0
    if n == 1:
        return 1
    prev, curr = 0, 1
    for _ in range(2, n+1):
        prev, curr = curr, prev + curr
    return curr

def gcd(a: int, b: int) -> int:
    if not isinstance(a, int) or isinstance(a, bool) or not isinstance(b, int) or isinstance(b, bool):
        raise TypeError("invalid arguments")
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a
