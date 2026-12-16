
import urllib.request
import json
from decimal import Decimal

# API URL
url = "https://open-rates.currencyfreaks.com/rates"

# Get live exchange rates
response = urllib.request.urlopen(url)

data = json.loads(response.read())

# Currency exchange rates
rates = data["rates"]

# Country-to-currency dictionary
countries = {
    "United States": "USD",
    "United Kingdom": "GBP",
    "Pakistan": "PKR",
    "India": "INR",
    "Canada": "CAD",
    "Australia": "AUD",
    "Japan": "JPY",
    "China": "CNY",
    "Germany": "EUR",
    "France": "EUR",
    "Italy": "EUR",
    "Spain": "EUR",
    "Saudi Arabia": "SAR",
    "United Arab Emirates": "AED",
    "Turkey": "TRY",
    "South Korea": "KRW",
    "Bangladesh": "BDT",
    "Brazil": "BRL",
    "Mexico": "MXN",
    "Russia": "RUB",
    "Switzerland": "CHF",
    "New Zealand": "NZD",
    "Singapore": "SGD",
    "South Africa": "ZAR",
    "Indonesia": "IDR",
    "Malaysia": "MYR",
    "Thailand": "THB",
    "Philippines": "PHP",
    "Vietnam": "VND",
    "Egypt": "EGP"
}

# Create final exchange dictionary
exchange_rates = {}

for country, currency in countries.items():

    if currency in rates:

        exchange_rates[country] = {
            "currency": currency,
            "rate": Decimal(str(rates[currency]))
        }

# Display exchange rates
print("Worldwide Exchange Rates")
print("Base Currency: USD")

def convert_currency(amount, to_country):

    to_rate = exchange_rates[to_country]["rate"]

    converted_amount = amount * to_rate

    return round(converted_amount, 2)
# Ask the user for information
print("\nWelcome to the USD Currency Converter!")

amount = Decimal(input("Enter USD amount: "))

print("\nAvailable countries:")

for country in exchange_rates:
    if country != "United States":
        print(country)

to_country = input("\nWhich currency do you want to convert to? ")

if to_country in exchange_rates:

    result = convert_currency(amount, to_country)

    print("\nCurrency Conversion")
    print("------------------------")
    print(f"USD Amount: ${amount}")
    print(f"Destination: {to_country}")
    print(f"Currency: {exchange_rates[to_country]['currency']}")
    print(f"Converted Amount: {result}")

else:
    print("Invalid country!")


