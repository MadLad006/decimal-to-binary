def main():
    try:
        dec = int(input("Enter a decimal number: ").replace(",", ""))        
    except ValueError:
        print("Invalid input. Please enter a non-negative integer.")
        return
    
    if dec < 0:
        print("Please enter a non-negative integer.")
        return

    print("Binary: ", get_binary(dec))


def get_binary(n):
    if n == 0:
        return "0"

    bits = []

    while n:
        n, bit = divmod(n, 2)
        bits.append(str(bit))
        
    return "".join(reversed(bits))


if __name__ == "__main__":
    main()
