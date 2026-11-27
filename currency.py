
import sys

EXCHANGE_RATE = 98

def inr_to_usd(inr):
    return inr / EXCHANGE_RATE

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python currency.py amount_in_inr")
        sys.exit(1)

    inr = float(sys.argv[1])
    usd = inr_to_usd(inr)

    print("Indian Rupees:", inr)
    print("US Dollars:", round(usd, 2))
