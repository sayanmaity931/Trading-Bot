import argparse
import logging
from bot.client import get_client
from bot.orders import place_order
from bot.validators import validate_inputs
from bot.logging_config import setup_logger

def main():
    log_file = setup_logger()

    print(f"📝 Logging to: {log_file}")

    parser = argparse.ArgumentParser()
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)
    parser.add_argument("--stop_price", type=float)

    args = parser.parse_args()

    try:
        validate_inputs(args.symbol, args.side, args.type, args.quantity, args.price, args.stop_price)

        client = get_client()

        print("\n📌 Order Request:")
        print(vars(args))

        logging.info(f"Order Request: {vars(args)}")

        order = place_order(
            client,
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price,
            args.stop_price
        )

        print("\n✅ Order Success:")
        print({
            "orderId": order.get("orderId"),
            "status": order.get("status"),
            "executedQty": order.get("executedQty"),
            "avgPrice": order.get("avgPrice")
        })

    except Exception as e:
        print(f"\n❌ Error: {e}")
        logging.error(f"Error occurred: {e}")


if __name__ == "__main__":
    main()