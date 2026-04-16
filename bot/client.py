import os
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from bot.logging_config import logger

def get_binance_client() -> Client:
    """
    Initializes and returns the Binance Futures Testnet client.
    Requires BINANCE_TESTNET_API_KEY and BINANCE_TESTNET_API_SECRET
    to be set in the environment.
    """
    api_key = os.environ.get("BINANCE_TESTNET_API_KEY")
    api_secret = os.environ.get("BINANCE_TESTNET_API_SECRET")

    if not api_key or not api_secret:
        logger.error("API credentials missing.")
        raise ValueError(
            "API credentials missing. Please set BINANCE_TESTNET_API_KEY "
            "and BINANCE_TESTNET_API_SECRET in your .env file."
        )

    try:
        logger.info("Initializing Binance Configured for Testnet.")
        # testnet=True routes futures to https://testnet.binancefuture.com
        client = Client(api_key, api_secret, testnet=True)
        return client
    except BinanceAPIException as e:
        logger.error(f"Binance API Exception during client init: {e}")
        raise
    except BinanceRequestException as e:
        logger.error(f"Binance Request Exception during client init: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error during client init: {e}")
        raise
