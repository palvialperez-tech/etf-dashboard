from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.sql import func
from datetime import datetime, timedelta
import pandas as pd
from .models import ETFInfo, ETFMetrics, HistoricalData, init_database
from config import Config

class DatabaseManager:
    def __init__(self):
        self.engine = init_database()
        self.Session = sessionmaker(bind=self.engine)
    
    def save_etf_info(self, etf_data):
        """Save or update ETF basic information"""
        session = self.Session()
        try:
            for data in etf_data:
                etf = session.query(ETFInfo).filter_by(symbol=data['symbol']).first()
                if etf:
                    for key, value in data.items():
                        if hasattr(etf, key):
                            setattr(etf, key, value)
                else:
                    etf = ETFInfo(**data)
                    session.add(etf)
            session.commit()
        finally:
            session.close()
    
    def save_etf_metrics(self, metrics_data):
        """Save daily ETF metrics"""
        session = self.Session()
        try:
            for data in metrics_data:
                metric = ETFMetrics(**data)
                session.add(metric)
            session.commit()
        finally:
            session.close()
    
    def save_historical_data(self, historical_data):
        """Save historical price data"""
        session = self.Session()
        try:
            for data in historical_data:
                exists = session.query(HistoricalData).filter_by(
                    symbol=data['symbol'], 
                    date=data['date']
                ).first()
                
                if not exists:
                    hist = HistoricalData(**data)
                    session.add(hist)
            session.commit()
        finally:
            session.close()
    
    def get_top_etfs(self, limit=20, date=None):
        """Get top performing ETFs based on overall score"""
        if date is None:
            date = datetime.utcnow().date()
        
        query = f"""
        WITH latest_metrics AS (
            SELECT DISTINCT ON (symbol) *
            FROM etf_metrics
            WHERE date::date <= '{date}'
            ORDER BY symbol, date DESC
        )
        SELECT 
            e.symbol,
            e.name,
            e.provider,
            e.expense_ratio,
            e.aum,
            e.category,
            e.replication_method,
            e.index_name,
            e.dividend_yield,
            m.daily_volume,
            m.avg_volume_30d,
            m.bid_ask_spread,
            m.tracking_error,
            m.liquidity_score,
            m.cost_score,
            m.tracking_score,
            m.overall_score
        FROM latest_metrics m
        JOIN etf_info e ON m.symbol = e.symbol
        ORDER BY m.overall_score DESC
        LIMIT {limit}
        """
        
        return pd.read_sql(query, self.engine)
    
    def get_historical_performance(self, symbol, days=30):
        """Get historical performance for a specific ETF"""
        end_date = datetime.utcnow()
        start_date = end_date - timedelta(days=days)
        
        query = f"""
        SELECT date, close, volume
        FROM historical_data
        WHERE symbol = '{symbol}'
        AND date BETWEEN '{start_date}' AND '{end_date}'
        ORDER BY date
        """
        
        return pd.read_sql(query, self.engine)