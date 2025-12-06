import math
from datetime import datetime

def main():
    print("Welcome to the Tire Volume Calculator")
    print("-------------------------------------")

    width = int(input("Enter the width of the tire in mm (ex 205): "))
    aspect_ratio = int(input("Enter the aspect ratio of the tire (ex 60): "))
    diameter = int(input("Enter the diameter of the wheel in inches (ex 15): "))

    volume = (math.pi * width**2 * aspect_ratio * (width * aspect_ratio + 2540 * diameter)) / 10000000000
    print(f"\nThe approximate volume is {volume:.2f} liters")

    price = 0
    if (width, aspect_ratio, diameter) == (185, 50, 14):
        price = 250
    elif (width, aspect_ratio, diameter) == (205, 60, 15):
        price = 320
    elif (width, aspect_ratio, diameter) == (215, 65, 16):
        price = 370
    elif (width, aspect_ratio, diameter) == (225, 45, 17):
        price = 410

    if price > 0:
        print(f"Estimated price for this tire size: ${price:.2f}")
    else:
        print("No price data available for this size.")

    buy_option = input("\nWould you like to purchase tires with these dimensions? (yes/no): ").strip().lower()
    phone = ""
    if buy_option == "yes":
        phone = input("Please enter your phone number: ").strip()

    today = datetime.now().strftime("%Y-%m-%d")
    with open("volumes.txt", "at") as file:
        file.write(f"{today}, {width}, {aspect_ratio}, {diameter}, {volume:.2f}")
        if phone:
            file.write(f", {phone}")
        file.write("\n")

    print("\nTire information has been saved in 'volumes.txt'. Thank you!")

if __name__ == "__main__":
    main()