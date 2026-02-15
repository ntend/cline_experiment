import sys

def fibonacci(n):
    """Calculates the Nth fibonacci number."""
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

def main():
    if len(sys.argv) > 1:
        try:
            n = int(sys.argv[1])
            print(f"Fibonacci({n}) = {fibonacci(n)}")
        except ValueError:
            print("Please provide an integer.")
    else:
        print("Usage: python fib.py <N>")

if __name__ == "__main__":
    main()
