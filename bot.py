# ============================================================
#  bot.py  —  메인 봇 루프(15분 마다 실행)
# ============================================================
import time
import logging
import schedule
import config as cfg
from exchange   import init_exchange, fetch_ohlcv, get_position, set_leverage, calc_qty, open_order, close_position
from indicators import add_indicators
from strategy   import get_signal, calc_sl_tp, Signal
from notifier   import send

logging.basicConfig(
    level   = logging.INFO,
    format  = "%(asctime)s [%(levelname)s] %(message)s",
    handlers= [logging.FileHandler("bot.log"), logging.StreamHandler()]
)
log = logging.getLogger(__name__)

exchange = init_exchange()
set_leverage(exchange)

def run():
    log.info("=== 봇 사이클 시작 ===")
    try:
        # 1. 데이터 수집
        df = fetch_ohlcv(exchange)
        df = add_indicators(df, cfg)

        curr_price = df["close"].iloc[-1]
        atr_val    = df["atr"].iloc[-1]
        signal     = get_signal(df, cfg)
        position   = get_position(exchange)

        log.info(f"가격: {curr_price:.2f} | RSI: {df['rsi'].iloc[-1]:.1f} | 시그널: {signal.value}")

        # 2. 포지션 없을 때 진입
        if position is None:
            if signal == Signal.HOLD:
                log.info("시그널 없음 — 대기")
                return

            side = "buy" if signal == Signal.LONG else "sell"
            sl, tp = calc_sl_tp(signal, curr_price, atr_val, cfg)
            qty    = calc_qty(exchange, curr_price, sl)

            log.info(f"진입: {side.upper()} | 수량: {qty} | SL: {sl:.2f} | TP: {tp:.2f}")
            open_order(exchange, side, qty, sl, tp)
            send(f"🚀 [{signal.value}] 진입\n가격: {curr_price:.2f}\nSL: {sl:.2f} / TP: {tp:.2f}")

        # 3. 포지션 있을 때 반대 시그널이면 청산
        else:
            pos_side = position["side"]  # "long" or "short"
            if (pos_side == "long"  and signal == Signal.SHORT) or \
               (pos_side == "short" and signal == Signal.LONG):
                log.info(f"반대 시그널 — {pos_side} 포지션 청산")
                close_position(exchange, position)
                send(f"🔄 포지션 청산 ({pos_side.upper()})")

    except Exception as e:
        log.error(f"오류 발생: {e}")
        send(f"⚠️ 봇 오류: {e}")

# ── 스케줄 설정 (15분마다 실행) ──
schedule.every(15).minutes.do(run)

if __name__ == "__main__":
    log.info("봇 시작 — Bybit BTC 선물 EMA+RSI 전략")
    run()  # 즉시 1회 실행
    while True:
        schedule.run_pending()
        time.sleep(1)
