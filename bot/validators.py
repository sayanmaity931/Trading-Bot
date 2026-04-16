import logging

def validate_inputs(symbol, side, order_type, quantity, price, stop_price):

    logging.info(f"Validating inputs: symbol={symbol}, side={side}, type={order_type}, qty={quantity}, price={price}, stop_price={stop_price}")

    if side not in ["BUY", "SELL"]:
        logging.error(f"Invalid side: {side}")
        raise ValueError("Side must be BUY or SELL")

    if order_type not in ["MARKET", "LIMIT", "STOP_LIMIT"]:
        logging.error(f"Invalid order type: {order_type}")
        raise ValueError("Invalid order type")

    if order_type == "LIMIT" and price is None:
        logging.error("LIMIT order missing price")
        raise ValueError("Price required for LIMIT order")

    if quantity <= 0:
        logging.error(f"Invalid quantity: {quantity}")
        raise ValueError("Quantity must be positive")

    if order_type == "STOP_LIMIT":
        if price is None or stop_price is None:
            logging.error(f"STOP_LIMIT missing values: price={price}, stop_price={stop_price}")
            raise ValueError("STOP_LIMIT requires both price and stop_price")

    logging.info("Input validation successful")