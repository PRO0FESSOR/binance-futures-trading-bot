import argparse
from bot.client import BinanceClient
from bot.orders import OrderService
from bot.validators import validate_inputs
from bot.logging_config import setup_logger

setup_logger()

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", type=float, required=True)
parser.add_argument("--price", type=float)

args = parser.parse_args()

try:
    validate_inputs(args)

    client = BinanceClient()
    service = OrderService(client.client)


    print("\nOrder Request:")
    print(vars(args))

    response = service.place_order(
        args.symbol,
        args.side,
        args.type,
        args.quantity,
        args.price
    )

    print("\nOrder Response:")
    print("Order ID:", response["orderId"])
    print("Status:", response["status"])
    print("Executed Qty:", response["executedQty"])
    print("Avg Price:", response.get("avgPrice", "N/A"))

    print("\nOrder Placed Successfully ✅")

except Exception as e:
    print("\nOrder Failed ❌")
    print(str(e))

