from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import yfinance as yf

app = FastAPI()

# 갈무리 사이트에서 데이터에 접근할 수 있게 허용 (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_methods=["*"],
    allow_headers=["*"],
)

# 수집할 지수 목록
TICKERS = {
    "KOSPI": "^KS11", "KOSDAQ": "^KQ11", 
    "DOW": "^DJI", "S&P500": "^GSPC", "NASDAQ": "^IXIC",
    "Shanghai": "000001.SS", "HangSeng": "^HSI", "Nikkei225": "^N225"
}

@app.get("/api/v1/indices")
def fetch_stock_indices():
    results = {}
    for name, ticker in TICKERS.items():
        stock = yf.Ticker(ticker)
        # 전일 대비 변화율 계산을 위해 2일치 데이터 호출
        hist = stock.history(period="2d")
        if not hist.empty:
            current = hist['Close'].iloc[-1]
            prev = hist['Close'].iloc[-2]
            change_pct = ((current - prev) / prev) * 100
            results[name] = {
                "price": round(current, 2),
                "change": round(change_pct, 2)
            }
    return results