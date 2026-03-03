from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, JSON, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from config import Config

Base = declarative_base()

class ETFInfo(Base):
    __tablename__ = 'etf_info'
    
    id = Column(Integer, primary_key=True)
    symbol = Column(String(10), unique=True, nullable=False)
    name = Column(String(200))
    provider = Column(String(50))
    expense_ratio = Column(Float)
    inception_date = Column(DateTime)
    aum = Column(Float)  # Assets Under Management in billions
    category = Column(String(100))
    index_name = Column(String(200))
    replication_method = Column(String(50))  # Physical, Synthetic, etc.
    dividend_yield = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class ETFMetrics(Base):
    __tablename__ = 'etf_metrics'
    
    id = Column(Integer, primary_key=True)
    symbol = Column(String(10), nullable=False)
    date = Column(DateTime, default=datetime.utcnow)
    
    # Performance metrics
    price = Column(Float)
    daily_volume = Column(Integer)
    avg_volume_30d = Column(Integer)
    bid_ask_spread = Column(Float)
    
    # Tracking metrics
    tracking_error = Column(Float)  # vs benchmark
    benchmark_return = Column(Float)
    etf_return = Column(Float)
    
    # Rankings
    liquidity_score = Column(Float)
    cost_score = Column(Float)
    tracking_score = Column(Float)
    overall_score = Column(Float)
    
    created_at = Column(DateTime, default=datetime.utcnow)

class HistoricalData(Base):
    __tablename__ = 'historical_data'
    
    id = Column(Integer, primary_key=True)
    symbol = Column(String(10), nullable=False)
    date = Column(DateTime, nullable=False)
    open = Column(Float)
    high = Column(Float)
    low = Column(Float)
    close = Column(Float)
    volume = Column(Integer)
    
    created_at = Column(DateTime, default=datetime.utcnow)

# Create tables
def init_database():
    engine = create_engine(Config.DATABASE_URL)
    Base.metadata.create_all(engine)
    return engine