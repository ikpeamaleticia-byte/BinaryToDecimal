def binary_to_decimal(binary_str):
    try:
        decimal_number = int(binary_str, 2)
        return decimal_number
    except ValueError:
        return "That is not Binary,please input binary"

binary_input = input("Enter a binary number: ")
print(f"Binary: {binary_input} -> Decimal: {binary_to_decimal(binary_input)}")