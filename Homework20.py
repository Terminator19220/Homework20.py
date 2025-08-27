"""import math

def get_square_values(start, end):
    squares = []
    for i in range(start, end + 1):
        root = math.isqrt(i)
        if root * root == i:
            squares.append(i)
    return squares

def separate_odd_even(numbers):
    odd = [n for n in numbers if n % 2 != 0]
    even = [n for n in numbers if n % 2 == 0]
    return odd, even

# Example usage:
start = int(input("Enter start of range: "))
end = int(input("Enter end of range: "))

square_values = get_square_values(start, end)
odd_squares, even_squares = separate_odd_even(square_values)

print(f"\nPerfect squares between {start} and {end}: {square_values}")
print(f"Odd squares: {odd_squares}")
print(f"Even squares: {even_squares}")"""

