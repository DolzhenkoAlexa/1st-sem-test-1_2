def modulo_11_check_sum(isbn_number: str):

    digits = [int(char) for char in isbn_number if char.isdigit()]

    check_digit = digits[-1]

    total = 0
    for i in range(len(digits) - 1):
        weight = 10
        digit = digits[i]
        total += digit * weight

    check_sum = total + check_digit
    return check_sum % 11 == 0
