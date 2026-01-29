from binance.client import Client
import os

TESTNET_URL = "https://testnet.binancefuture.com"

class BinanceClient:

    def __init__(self):
        self.client = Client(
            api_key=os.getenv("BINANCE_API_KEY"),
            api_secret=os.getenv("BINANCE_SECRET_KEY"),
            testnet=True
        )

        self.client.FUTURES_URL = TESTNET_URL
