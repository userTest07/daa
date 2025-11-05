import time

def fibonacci_non_recursive(n):

    if n <= 0:
        return 0
    if n == 1:
        return 1

    a, b = 0, 1

    for i in range(n-1):
        c = a + b
        a = b
        b = c
    
    return b

def fibonacci_recursive(n):
    
    if n <= 0:
        return 0
    if n == 1:
        return 1
    
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)

if __name__ == "__main__":
    
    n = 25

    start_non_recur_time = time.time()
    result_nr = fibonacci_non_recursive(n)
    end_non_recur_time = time.time()
    time_non_recur = (end_non_recur_time - start_non_recur_time) * 1_000_000
    
    start_recur_time = time.time()
    result_r = fibonacci_recursive(n)
    end_recur_time = time.time()
    time_recur = (end_recur_time - start_recur_time) * 1_000_000
    
    print(f"Non-Recursive Fibonacci Series F({n}): ", result_nr)
    print("Non-Recursive Fibonacci Series time: ", time_non_recur)
    print("Non-Recursive Fibonacci Series time Complexity is T(N) and Space Complexity is O(N)")

    print(f"Recursive Fibonacci Series F({n}): ", result_r)
    print("Recursive Fibonacci Series time: ", time_recur)
    print("Recursive Fibonacci Series time Complexity is T(N^2) and Space Complexity is O(N)")
