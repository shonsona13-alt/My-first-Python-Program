def square_numbers(start, end):
    odd_squares = []
    even_squares = []

    for num in range(start, end + 1):
        square = num ** 2

        if square % 2 == 0:
            even_squares.append(square)
        else:
            odd_squares.append(square)

    print("Even squares:", even_squares)
    print("Odd squares:", odd_squares)


square_numbers(1, 10)