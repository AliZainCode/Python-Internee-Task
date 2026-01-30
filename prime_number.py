def find_primes(n):
    primes_list = []

    if n < 2:
        return primes_list

    for a in range(2, n):
        for i in range(2, a):
            if a % i == 0:
                break
        else:
            primes_list.append(a)

    return primes_list

while True:
    try:
        n = int(input("Enter a number to find primes less than: "))

        primes = find_primes(n)

        if not primes:
            print("No primes less than 2\n")
        else:
            print(f"Prime numbers less than {n}: {primes}\n")

    except ValueError:
        print("Invalid input! Please enter an integer number.\n")
