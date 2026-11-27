def main():

    try:
        dec = int(input("Enter a decimal number: ").replace(",", ""))

        if dec < 0:
            print("Please enter a non-negative integer.")
            return
        
    except ValueError:
        print("Invalid input. Please enter a non-negative integer.")
        return
    
    binary = get_binary(dec)

    print("Binary: ", end="")
    for i in binary:
        print(i, end="")

def get_binary(n):

    if n == 0:
        return [0]

    reverse_binary_list = []

    while n > 1:
        x = n % 2
        n = n // 2
        reverse_binary_list.append(x)
    reverse_binary_list.append(1)

    binary_list = []

    for i in range(len(reverse_binary_list)):
        binary_list.append(reverse_binary_list[-(i + 1)])

    return binary_list

if __name__ == "__main__":
    main()
