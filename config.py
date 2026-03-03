import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Database configuration
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_PORT = os.getenv('DB_PORT', '5432')
    DB_NAME = os.getenv('DB_NAME', 'etf_analysis')
    DB_USER = os.getenv('DB_USER', 'postgres')
    DB_PASSWORD = os.getenv('DB_PASSWORD', 'postgres')
    
    # Database URL
    DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    
    # ETFs to track (major providers)
    ETF_PROVIDERS = {
        'Vanguard': ['VOO', 'VTI', 'BND', 'VXUS', 'VEU', 'VEA', 'VWO', 'VV', 'VTV', 'VUG'],
        'BlackRock': ['IVV', 'IJH', 'IWM', 'AGG', 'EFA', 'EEM', 'TLT', 'IEMG', 'LQD', 'HYG'],
        'State Street': ['SPY', 'GLD', 'XLF', 'XLE', 'XLK', 'XLV', 'XLI', 'XLP', 'XLU', 'XLY'],
        'Invesco': ['QQQ', 'PSQ', 'RSP'],
        'Schwab': ['SCHD', 'SCHX', 'SCHF', 'SCHE', 'SCHB']
    }
    
    # Scoring weights for ranking
    RANKING_WEIGHTS = {
        'expense_ratio': 0.30,
        'liquidity': 0.25,
        'tracking_error': 0.20,
        'aum': 0.15,
        'dividend_yield': 0.10
    }