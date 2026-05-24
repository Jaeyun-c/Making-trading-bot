# ============================================================
#  exchange.py  —  Bybit API 연동 (ccxt)
#(BYBIT 선물 API 연동)

# ============================================================
import ccxt
import pandas as pd
import config as cfg

def init_exchange() -> ccxt.bybit:
    exchange = ccxt.bybit({
        "apiKey":  cfg.API_KEY,
        "secret":  cfg.API_SECRET,
        "options": {"defaultType": "future"},
    })
    if cfg.TESTNET:
        exchange.set_sandbox_mode(True)
    exchange.load_markets()
    return exchange

def fetch_ohlcv(exchange: ccxt.bybit, limit: int = 200) -> pd.DataFrame:
    raw = exchange.fetch_ohlcv(cfg.SYMBOL, cfg.TIMEFRAME, limit=limit)
    df  = pd.DataFrame(raw, columns=["timestamp","open","high","low","close","volume"])
    df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms")
    return df.set_index("timestamp")

def get_balance(exchange: ccxt.bybit) -> float:
    bal = exchange.fetch_balance({"type": "future"})
    return bal["USDT"]["free"]

def get_position(exchange: ccxt.bybit) -> dict | None:
    positions = exchange.fetch_positions([cfg.SYMBOL])
    for p in positions:
        if p["contracts"] and p["contracts"] > 0:
            return p
    return None

def set_leverage(exchange: ccxt.bybit):
    exchange.set_leverage(cfg.LEVERAGE, cfg.SYMBOL)

def calc_qty(exchange: ccxt.bybit, price: float, sl_price: float) -> float:
    """리스크 기반 수량 계산 (잔고 × RISK_PCT ÷ 손절폭)"""
    balance  = get_balance(exchange)
    risk_amt = balance * cfg.RISK_PCT
    sl_dist  = abs(price - sl_price)
    qty      = risk_amt / sl_dist
    # 거래소 최소 단위에 맞게 반올림
    precision = exchange.markets[cfg.SYMBOL]["precision"]["amount"]
    return exchange.amount_to_precision(cfg.SYMBOL, qty)

def open_order(exchange: ccxt.bybit, side: str, qty: float, sl: float, tp: float):
    """시장가 진입 + SL/TP 설정"""
    exchange.create_order(
        symbol   = cfg.SYMBOL,
        type     = "market",
        side     = side,
        amount   = float(qty),
        params   = {
            "stopLoss":   {"triggerPrice": sl, "type": "market"},
            "takeProfit": {"triggerPrice": tp, "type": "market"},
        }
    )

def close_position(exchange: ccxt.bybit, position: dict):
    """현재 포지션 시장가 청산"""
    side = "sell" if position["side"] == "long" else "buy"
    exchange.create_order(
        cfg.SYMBOL, "market", side, position["contracts"],
        params={"reduceOnly": True}
    )
