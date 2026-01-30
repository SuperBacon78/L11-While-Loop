#what are all then armstrong numbers
#153, 370, 9474
for num in range(1, 1000):
    digits = str(num)
    power = len(digits)
    sum_of_powers = sum(int(digit) ** power for digit in digits)
    if num == sum_of_powers:
        print(f"{num} is an Armstrong number")
