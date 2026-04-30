from oandapyV20 import API
import oandapyV20.endpoints.instruments as instruments
import oandapyV20.endpoints.orders as orders
import oandapyV20.endpoints.accounts as accounts
from dotenv import load_dotenv
import os

load_dotenv("config.env")

api = API(
    access_token=os.getenv("OANDA_API_KEY"),
    environment=os.getenv("OANDA_ENV")
)

ACCOUNT_ID = os.getenv("OANDA_ACCOUNT_ID")


def get_balance():
    r = accounts.AccountSummary(ACCOUNT_ID)
    api.request(r)
    return float(r.response["account"]["balance"])


def get_candles(pair="EUR_USD", granularity="M15", count=200):
    params = {
        "granularity": granularity,
        "count": count,
        "price": "M"
    }
    r = instruments.InstrumentsCandles(
        instrument=pair,
        params=params
    )
    api.request(r)
    return r.response["candles"]


def place_order(pair, units, direction, stop_loss, take_profit):
    data = {
        "order": {
            "instrument": pair,
            "units": str(units if direction == "BUY" else -units),
            "type": "MARKET",
            "positionFill": "DEFAULT",
            "stopLossOnFill": {"price": f"{stop_loss:.5f}"},
            "takeProfitOnFill": {"price": f"{take_profit:.5f}"}
        }
    }

    r = orders.OrderCreate(ACCOUNT_ID, data=data)
    api.request(r)
    return r.response