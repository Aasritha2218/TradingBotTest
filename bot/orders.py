from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from bot.logging_config import logger

def place_order(client: Client, symbol: str, side: str, order_type: str, quantity: float, price: float = None) -> dict:
    """
    Places an order on Binance Futures Testnet and returns the response.
    Handles MARKET, LIMIT, and STOP_MARKET orders.
    """
    try:
        kwargs = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }
        
        if order_type == 'LIMIT':
            if price is None:
                raise ValueError("Price is required for LIMIT orders.")
            kwargs['price'] = price
            kwargs['timeInForce'] = 'GTC'
            
        elif order_type == 'STOP_MARKET':
            if price is None:
                raise ValueError("Stop Price is required for STOP_MARKET orders.")
            kwargs['stopPrice'] = price
        
        logger.info(f"Placing {order_type} {side} order for {quantity} {symbol}.")
        logger.info(f"Order request params: {kwargs}")

        response = client.futures_create_order(**kwargs)
        
        logger.info(f"Order placed successfully: Order ID {response.get('orderId')}")
        logger.info(f"Order response details: {response}")
        
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Exception while placing order: {e.status_code} - {e.message}")
        raise
    except BinanceRequestException as e:
        logger.error(f"Binance Request Exception while placing order: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error while placing order: {e}")
        raise
