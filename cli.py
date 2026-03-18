from binance.client import Client
import argparse
import logging

API_KEY = "pzFxwHr2JqMCDuLCv9UhQyotvL0mNqSSb2gEgbStOeFSgITrCf5gE9E6d7yUhZeF"
API_SECRET = "nzwEnCGesH8Ea80MTRFKDL32tmypJeAMhD7Xm584UlL5LBsDuC2EJqMrCMTYRgY0"

client = Client(API_KEY, API_SECRET)
client.FUTURES_URL = "https://testnet.binancefuture.com"

logging.basicConfig(
    filename="trading_bot.log",
    level=logging.INFO
)

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True)
parser.add_argument("--price")

args = parser.parse_args()

try:

    if args.type == "MARKET":

        order = client.futures_create_order(
            symbol=args.symbol,
            side=args.side,
            type="MARKET",
            quantity=args.quantity
        )

    else:

        order = client.futures_create_order(
            symbol=args.symbol,
            side=args.side,
            type="LIMIT",
            quantity=args.quantity,
            price=args.price,
            timeInForce="GTC"
        )

    print("Order placed successfully")
    print(order)

    logging.info(order)

except Exception as e:

    print("Error:", e)
    logging.error(e)