# ============================================================
#  strategy.py  —  EMA + RSI 시그널 생성
# (LONG/SHORT/HOLD 시그널 생성)
# ============================================================
import pandas as pd
from enum import Enum

class Signal(Enum):
    LONG  = "LONG"
    SHORT = "SHORT"
    HOLD  = "HOLD"

def get_signal(df: pd.DataFrame, cfg) -> Signal:
    """
    마지막 봉 기준 시그널 반환
    롱  : EMA 골든크로스 + RSI < 과매수
    숏  : EMA 데드크로스  + RSI > 과매도
    홀드: 조건 미충족
    """
    if len(df) < 2:
        return Signal.HOLD

    prev = df.iloc[-2]
    curr = df.iloc[-1]

    golden_cross = (prev["ema_fast"] <= prev["ema_slow"]) and (curr["ema_fast"] > curr["ema_slow"])
    dead_cross   = (prev["ema_fast"] >= prev["ema_slow"]) and (curr["ema_fast"] < curr["ema_slow"])

    rsi_ok_long  = curr["rsi"] < cfg.RSI_OB   # 과매수 아닐 때 롱
    rsi_ok_short = curr["rsi"] > cfg.RSI_OS   # 과매도 아닐 때 숏

    if golden_cross and rsi_ok_long:
        return Signal.LONG
    if dead_cross and rsi_ok_short:
        return Signal.SHORT
    return Signal.HOLD

def calc_sl_tp(signal: Signal, price: float, atr_val: float, cfg) -> tuple[float, float]:
    """ATR 기반 손절/익절 가격 계산"""
    sl_dist = atr_val * cfg.ATR_SL_MULT
    tp_dist = atr_val * cfg.ATR_TP_MULT

    if signal == Signal.LONG:
        return price - sl_dist, price + tp_dist
    else:  # SHORT
        return price + sl_dist, price - tp_dist
