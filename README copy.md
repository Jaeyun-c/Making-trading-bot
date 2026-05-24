# Bybit BTC 선물 트레이딩 봇

## 전략
- **EMA 골든/데드크로스** (20/50) + **RSI 필터** (14)
- **ATR 기반** 동적 손절·익절

## 파일 구조
```
bybit_bot/
├── config.py       # API 키, 전략 파라미터 설정
├── indicators.py   # EMA, RSI, ATR 계산
├── strategy.py     # 시그널 생성 (LONG/SHORT/HOLD)
├── exchange.py     # Bybit API 연동 (ccxt)
├── notifier.py     # 텔레그램 알림
├── bot.py          # 메인 루프
└── requirements.txt
```

## 시작 방법
```bash
# 1. 패키지 설치
pip install -r requirements.txt

# 2. config.py에서 API 키 입력 (TESTNET=True 상태로 시작!)
# 3. 봇 실행
python bot.py
```

## 권장 순서
1. Bybit 테스트넷 API 키 발급
2. config.py 설정 후 테스트넷에서 2~4주 운용
3. 결과 확인 후 실계좌 전환 (TESTNET=False)

## 주의사항
- 레버리지는 처음에 3~5x 이하로 시작
- RISK_PCT=0.01 → 잔고의 1%만 리스크 노출
- 반드시 백테스트 후 실거래 진행
