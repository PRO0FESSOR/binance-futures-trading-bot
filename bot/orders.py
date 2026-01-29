import logging

class OrderService:

    def __init__(self, client):
        self.client = client

    def place_order(self, symbol, side, order_type, quantity, price=None):

        try:
            logging.info(f"Placing Order: {symbol} {side} {order_type}")

            if order_type == "MARKET":
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="MARKET",
                    quantity=quantity
                )

            else:
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="LIMIT",
                    timeInForce="GTC",
                    quantity=quantity,
                    price=price
                )

            logging.info(order)
            return order

        except Exception as e:
            logging.error(str(e))
            raise

