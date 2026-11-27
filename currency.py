
import sys

EXCHANGE_RATE = 98

def inr_to_usd(inr):
    return inr / EXCHANGE_RATE

def usd_to_inr(usd):
    return usd * EXCHANGE_RATE

if __name__ == "__main__":

    if len(sys.argv) != 3:
        print("Usage: python currency.py amount conversion_type")
        print("Use INR for INR to USD")
        print("Use USD for USD to INR")
        sys.exit(1)

    amount = float(sys.argv[1])
    conversion_type = sys.argv[2].upper()

    if conversion_type == "INR":
        result = inr_to_usd(amount)
        print("Indian Rupees:", amount)
        print("US Dollars:", round(result, 2))

    elif conversion_type == "USD":
        result = usd_to_inr(amount)
        print("US Dollars:", amount)
        print("Indian Rupees:", round(result, 2))

    else:
        print("Invalid conversion type")
        sys.exit(1)
