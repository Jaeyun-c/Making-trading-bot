# ============================================================
#  config.py  —  봇 설정 파일(api 키, 전략 파라미터 설정)

# ============================================================

# Bybit API (테스트넷은 testnet=True로 설정)
API_KEY    = "YOUR_API_KEY"
API_SECRET = "YOUR_API_SECRET"
TESTNET    = True   # 실거래 시 False로 변경

# 거래 설정
SYMBOL     = "BTC/USDT:USDT"   # Bybit 선물 심볼
TIMEFRAME  = "15m"              # 캔들 타임프레임
LEVERAGE   = 5                  # 레버리지 (처음엔 낮게)
RISK_PCT   = 0.01               # 잔고 대비 리스크 비율 (1%)

# EMA 설정
EMA_FAST   = 20
EMA_SLOW   = 50

# RSI 설정
RSI_PERIOD = 14
RSI_OB     = 70    # 과매수 (Overbought)
RSI_OS     = 30    # 과매도 (Oversold)

# ATR 설정 (손절/익절)
ATR_PERIOD      = 14
ATR_SL_MULT     = 1.5   # 손절: ATR × 1.5
ATR_TP_MULT     = 3.0   # 익절: ATR × 3.0

# 텔레그램 알림 (선택)
TELEGRAM_TOKEN   = ""   # 봇 토큰
TELEGRAM_CHAT_ID = ""   # 채팅 ID
