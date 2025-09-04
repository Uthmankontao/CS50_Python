# let's implement a program that:
# Expects the user to specify as a command-line argument the number of Bitcoins, n, that they would like to buy.
# If that argument cannot be converted to a float, the program should exit via sys.exit with an error message.
# Queries the API for the CoinCap Bitcoin Price Index at rest.coincap.io/v3/assets/bitcoin?apiKey=YourApiKey.
# You should replace YourApiKey with the actual API key you obtained from your CoinCap account dashboard, 
# which returns a JSON object, among whose nested keys is the current price of Bitcoin as a float. 
# Be sure to catch any exceptions.
# Outputs the current cost of Bitcoins in USD to four decimal places, using , as a thousands separator.
import requests
import sys
import inflect
import json

import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("APIKEY")
print(api_key)
def main():
    coin = get_user_bitcoin()
    get_price(coin)    
    
def get_user_bitcoin():
    if len(sys.argv) <= 1:
        sys.exit("Missing command-line argument")
    try:
        bitcoin = sys.argv[1]
        if not bitcoin.isalpha():
            bitcoin = float(bitcoin)
        else:
            sys.exit("Command-line argument is not a number")
    except ValueError:
        pass
    return bitcoin

def get_price(bitcoin):
    try:
        response = requests.get(f"https://rest.coincap.io/v3/assets/bitcoin?{api_key}")
    except requests.RequestException:
        sys.exit("Something went wrong with your API")
        
    else:
        o = response.json()

    data = o["data"]
    unit_price = float(data['priceUsd'])

    price_Usd = bitcoin * unit_price
    price_Usd = round(price_Usd, 4)
    p = inflect.engine()

    print(f"${p.number_to_words(price_Usd, threshold=10)}")


if __name__ == "__main__":
    main()