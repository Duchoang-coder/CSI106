count = 0

while count < 10:
    while True:
        try:
            distance = float(input("The kilometers the taxi travel = "))
            if distance <= 0 or distance >= 10000:
                print("Invalid distance. Please enter again!")
            else:
                break
        except ValueError:
            print("Please enter a valid number!")

    if distance <= 1:
        fare = 15000
    elif distance <= 10:
        fare = 15000 + 13500 * (distance - 1)
    else:
        fare = 15000 + 13500 * 9 + (distance - 10) * 11000

    if distance > 120:
        fare *= 0.9

    print(f"The total taxi fare: {round(fare, 2):,} VND")
    print("--------------------------------------------")

    count += 1

print("***END***")