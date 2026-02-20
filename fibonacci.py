def print_fibonacci_series(count: int) -> None:
    """Print the Fibonacci series up to `count` terms."""
    if count <= 0:
        print("Please provide a positive integer.")
        return

    a, b = 0, 1
    series = []
    for _ in range(count):
        series.append(str(a))
        a, b = b, a + b

    print(" ".join(series))


if __name__ == "__main__":
    terms = 10
    print_fibonacci_series(terms)
