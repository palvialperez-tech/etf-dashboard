import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import time
import logging
from concurrent.futures import ThreadPoolExecutor, as_completed
import random

logger = logging.getLogger(__name__)

class SimpleETFScraper:
    def __init__(self):
        # Lista reducida de ETFs populares para empezar
        self.etf_list = [
            'SPY', 'IVV', 'VOO', 'QQQ', 'VTI', 'IWM', 'EFA', 'EEM',
            'AGG', 'BND', 'GLD', 'TLT', 'HYG', 'LQD', 'IEMG'
        ]
        
    def fetch_with_delay(self, symbol, delay=2):
        """Fetch con delay para evitar rate limiting"""
        try:
            time.sleep(delay)  # Delay entre requests
            ticker = yf.Ticker(symbol)
            return ticker
        except Exception as e:
            logger.error(f"Error fetching {symbol}: {e}")
            return None
    
    def fetch_etf_info(self, symbol):
        """Fetch ETF information"""
        try:
            ticker = self.fetch_with_delay(symbol, delay=1)
            if not ticker:
                return None
                
            info = ticker.info
            
            return {
                'symbol': symbol,
                'name': info.get('longName', info.get('shortName', symbol)),
                'provider': self._extract_provider(info.get('longName', '')),
                'expense_ratio': info.get('annualReportExpenseRatio', 0),
                'aum': info.get('totalAssets', 0) / 1e9 if info.get('totalAssets') else 0,
                'category': info.get('category', 'N/A'),
                'dividend_yield': info.get('yield', info.get('dividendYield', 0))
            }
        except Exception as e:
            logger.error(f"Error in fetch_etf_info for {symbol}: {e}")
            return None
    
    def fetch_current_metrics(self, symbol):
        """Fetch current metrics"""
        try:
            ticker = self.fetch_with_delay(symbol, delay=1)
            if not ticker:
                return None
                
            info = ticker.info
            
            # Get historical data
            try:
                hist = ticker.history(period="5d")
            except:
                hist = pd.DataFrame()
            
            # Calculate metrics
            volume = info.get('volume', 0)
            avg_volume = hist['Volume'].mean() if not hist.empty else volume
            
            # Simple scoring
            liquidity_score = min(volume / 1000000, 1.0) if volume > 0 else 0.1
            cost_score = max(0, 1 - (info.get('annualReportExpenseRatio', 0.5) * 10))
            tracking_score = 0.7  # Default
            
            return {
                'symbol': symbol,
                'date': datetime.now(),
                'price': info.get('regularMarketPrice', info.get('currentPrice', 0)),
                'daily_volume': volume,
                'avg_volume_30d': avg_volume,
                'liquidity_score': min(liquidity_score, 1.0),
                'cost_score': min(max(cost_score, 0), 1.0),
                'tracking_score': tracking_score,
                'overall_score': 0
            }
        except Exception as e:
            logger.error(f"Error fetching metrics for {symbol}: {e}")
            return None
    
    def fetch_historical_data(self, symbol, period="1mo"):
        """Fetch historical data"""
        try:
            ticker = self.fetch_with_delay(symbol, delay=1)
            if not ticker:
                return []
                
            hist = ticker.history(period=period)
            
            if hist.empty:
                return []
            
            data = []
            for date, row in hist.iterrows():
                data.append({
                    'symbol': symbol,
                    'date': date.to_pydatetime(),
                    'open': float(row['Open']),
                    'high': float(row['High']),
                    'low': float(row['Low']),
                    'close': float(row['Close']),
                    'volume': int(row['Volume'])
                })
            
            return data
        except Exception as e:
            logger.error(f"Error in historical data for {symbol}: {e}")
            return []
    
    def fetch_all_etfs(self):
        """Fetch all ETFs sequentially to avoid rate limiting"""
        logger.info(f"Fetching data for {len(self.etf_list)} ETFs")
        
        etf_info_list = []
        etf_metrics_list = []
        historical_data_list = []
        
        for i, symbol in enumerate(self.etf_list):
            logger.info(f"Processing {symbol} ({i+1}/{len(self.etf_list)})")
            
            # Fetch info
            info = self.fetch_etf_info(symbol)
            if info:
                etf_info_list.append(info)
            
            # Fetch metrics
            metrics = self.fetch_current_metrics(symbol)
            if metrics:
                etf_metrics_list.append(metrics)
            
            # Fetch historical
            historical = self.fetch_historical_data(symbol)
            if historical:
                historical_data_list.extend(historical)
            
            # Longer delay between different symbols
            if i < len(self.etf_list) - 1:
                time.sleep(3)
        
        # Calculate overall scores
        if etf_metrics_list:
            etf_metrics_list = self._calculate_scores(etf_metrics_list)
        
        logger.info(f"Fetched: {len(etf_info_list)} ETFs info, "
                   f"{len(etf_metrics_list)} metrics, "
                   f"{len(historical_data_list)} historical points")
        
        return etf_info_list, etf_metrics_list, historical_data_list
    
    def _calculate_scores(self, metrics_list):
        """Calculate overall scores"""
        if not metrics_list:
            return metrics_list
        
        # Normalize scores
        liquidity_scores = [m['liquidity_score'] for m in metrics_list]
        cost_scores = [m['cost_score'] for m in metrics_list]
        
        # Simple overall score
        for i, metric in enumerate(metrics_list):
            metric['overall_score'] = (
                metric['liquidity_score'] * 0.4 +
                metric['cost_score'] * 0.4 +
                metric['tracking_score'] * 0.2
            )
        
        # Sort by score
        metrics_list.sort(key=lambda x: x['overall_score'], reverse=True)
        
        return metrics_list
    
    def _extract_provider(self, name):
        """Extract provider from name"""
        providers = {
            'Vanguard': 'Vanguard',
            'iShares': 'BlackRock',
            'SPDR': 'State Street',
            'Invesco': 'Invesco',
            'Schwab': 'Schwab'
        }
        
        name_lower = name.lower()
        for key, provider in providers.items():
            if key.lower() in name_lower:
                return provider
        return 'Other'