import logging

def place_order(client, symbol, side, order_type, quantity, price=None , stop_price=None):
    try:
        if order_type == "MARKET":
            
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        elif order_type == "STOP_LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP_LIMIT",
                quantity=quantity,
                price=price,
                stopPrice=stop_price,
                timeInForce="GTC"
            )


        else:
            raise ValueError("Invalid order type")

        logging.info(f"Order Response: {order}")
        logging.info(f"Placing {order_type} order | {side} | {symbol} | Qty: {quantity} | Price: {price}")
        return order

    except Exception as e:
        logging.error(f"Order failed: {e}")
        raise