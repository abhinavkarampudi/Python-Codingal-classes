
print("=" * 45)
print("       ARMSTRONG NUMBER CHECKER")
print("=" * 45)

number = input("\nEnter a positive integer: ")

if not number.isdigit():
    print("\nInvalid input! Please enter numbers only.")

else:
    num = int(number)

    if num == 0:
        print("\n0 is an Armstrong number.")

    else:

        digit_count = len(number)

        print("\nNumber Analysis")
        print("-" * 30)
        print(f"Original Number : {num}")
        print(f"Number of Digits: {digit_count}")

        total = 0

        print("\nPower Calculations")
        print("-" * 30)

        for digit in number:
            power = int(digit) ** digit_count
            total = total + power

            print(f"{digit}^{digit_count} = {power}")

        print("-" * 30)
        print(f"Total Sum = {total}")

        print("\nFinal Result")
        print("=" * 45)

        if total == num:
            print(f"SUCCESS! {num} is an Armstrong Number!")
        else:
            print(f"{num} is NOT an Armstrong Number.")


        print("\nAdditional Information")
        print("-" * 30)

        if total == num:
            print("The sum of the powered digits equals")
            print("the original number.")
        else:
            print(f"Difference = {abs(num - total)}")

        print("\nThank you for using the program!")
        print("=" * 45)
