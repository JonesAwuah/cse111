# CREATIVE FEATURE:
# I added a 5% discount for purchases over $50 and a customer tip message.
import csv
from datetime import datetime


def read_dictionary(filename, key_column_index):
    """
    Reads a CSV file into a dictionary.
    Key is taken from key_column_index.
    """
    dictionary = {}

    try:
        with open(filename, "r", newline="") as file:
            reader = csv.reader(file)
            next(reader)  # Skip header

            for row in reader:
                if len(row) > 0:
                    key = row[key_column_index]
                    dictionary[key] = row

    except FileNotFoundError:
        print(f"ERROR: Cannot find {filename}. Please check the file location.")
        raise

    except KeyError:
        print("ERROR: A KeyError occurred while reading the dictionary.")
        raise

    return dictionary


def main():
    try:
        # Load products
        products = read_dictionary("products.csv", 0)

        print("\n========================================================")
        print("                SUNSHINE GROCERY STORE")
        print("                  Fresh • Fast • Friendly")
        print("========================================================\n")

        with open("request.csv", "r", newline="") as file:
            reader = csv.reader(file)
            next(reader)  # Skip header

            total_items = 0
            subtotal = 0

            print("Items Purchased:")
            print("--------------------------------------------------------")

            for row in reader:
                product_number = row[0]
                quantity = int(row[1])

                try:
                    product = products[product_number]
                except KeyError:
                    print(f"ERROR: Item '{product_number}' not found in the product list.")
                    continue

                name = product[1]
                price = float(product[2])
                line_total = price * quantity

                print(f"{name:30} Qty: {quantity:<3} @ ${price:.2f}")

                subtotal += line_total
                total_items += quantity

        # Discount Feature (Creativity)
        discount = 0
        if subtotal > 50:
            discount = subtotal * 0.05

        # Tax & Total
        tax = subtotal * 0.06
        total = subtotal + tax - discount

        print("--------------------------------------------------------")
        print(f"Number of Items:       {total_items}")
        print(f"Subtotal:            ${subtotal:.2f}")
        print(f"Discount (5%):       -${discount:.2f}")
        print(f"Sales Tax (6%):       ${tax:.2f}")
        print(f"TOTAL DUE:           ${total:.2f}")
        print("--------------------------------------------------------")

        # Date & Time
        now = datetime.now()
        print("Date & Time:", now.strftime("%Y-%m-%d %H:%M:%S"))

        print("\nThank you for shopping at Sunshine Grocery Store!")
        print("Customer Tip: Try our fresh fruit section next time!")
        print("========================================================\n")

    except FileNotFoundError:
        print("ERROR: One of the required files is missing.")

    except KeyError:
        print("ERROR: A key lookup failed. Please check your CSV files.")


# Program Entry Point (fixed!)
if __name__ == "__main__":
    main()