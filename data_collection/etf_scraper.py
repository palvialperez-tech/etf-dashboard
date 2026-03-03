import requests
from bs4 import BeautifulSoup
import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import time
import logging
from concurrent.futures import ThreadPoolExecutor, as_completed
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ETFScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        # Configurar sesión con reintentos
        self.session = requests.Session()
        retry_strategy = Retry(
            total=3,
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504],
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)
        
        # Cache para datos de Yahoo Finance
        self.ticker_cache = {}
        self.cache_expiry = {}
        self.cache_duration = 3600  # 1 hora
    
    def fetch_etf_info_yahoo(self, symbol):
        """Fetch ETF information from Yahoo Finance con caché"""
        try:
            # Verificar caché
            if symbol in self.cache_expiry:
                if datetime.now() < self.cache_expiry[symbol]:
                    return self.ticker_cache[symbol]
            
            # Intentar obtener datos con timeout
            ticker = yf.Ticker(symbol)
            
            # Verificar si el ticker existe
            try:
                info = ticker.info
                if not info or 'regularMarketPrice' not in info:
                    logger.warning(f"No data available for {symbol}")
                    return None
            except Exception as e:
                logger.error(f"Error getting info for {symbol}: {e}")
                return None
            
            # Procesar información
            result = {
                'symbol': symbol,
                'name': info.get('longName', info.get('shortName', symbol)),
                'provider': self._extract_provider(info.get('longName', '')),
                'expense_ratio': info.get('annualReportExpenseRatio', 
                                         info.get('annualHoldingsTurnover', 0)),
                'inception_date': self._parse_date(info.get('fundInceptionDate')),
                'aum': info.get('totalAssets', 0) / 1e9 if info.get('totalAssets') else 0,
                'category': info.get('category', 'N/A'),
                'index_name': info.get('indexName', 'N/A'),
                'replication_method': self._determine_replication(info),
                'dividend_yield': info.get('yield', info.get('dividendYield', 0))
            }
            
            # Guardar en caché
            self.ticker_cache[symbol] = result
            self.cache_expiry[symbol] = datetime.now() + timedelta(seconds=self.cache_duration)
            
            return result
            
        except Exception as e:
            logger.error(f"Error fetching {symbol}: {e}")
            return None
    
    def fetch_current_metrics(self, symbol):
        """Fetch current trading metrics con mejor manejo de errores"""
        try:
            ticker = yf.Ticker(symbol)
            info = ticker.info
            
            # Verificar datos mínimos
            if not info or 'regularMarketPrice' not in info:
                logger.warning(f"Insufficient data for {symbol}")
                return None
            
            # Obtener datos históricos con manejo de errores
            try:
                hist = ticker.history(period="1mo")
                if hist.empty:
                    logger.warning(f"No historical data for {symbol}")
                    hist = pd.DataFrame()
            except Exception as e:
                logger.error(f"Error getting historical data for {symbol}: {e}")
                hist = pd.DataFrame()
            
            # Calcular métricas
            current_price = info.get('regularMarketPrice', info.get('currentPrice', 0))
            volume = info.get('volume', 0)
            avg_volume = hist['Volume'].mean() if not hist.empty else volume
            
            # Calcular tracking error (simplificado)
            tracking_error = self._calculate_tracking_error_simplified(ticker, hist)
            
            # Calcular scores
            liquidity_score = self._calculate_liquidity_score(volume, avg_volume)
            cost_score = self._calculate_cost_score(info)
            tracking_score = self._calculate_tracking_score(info, tracking_error)
            
            result = {
                'symbol': symbol,
                'date': datetime.utcnow(),
                'price': current_price,
                'daily_volume': volume,
                'avg_volume_30d': avg_volume,
                'bid_ask_spread': info.get('bidAskSpread', 0),
                'tracking_error': tracking_error,
                'benchmark_return': 0,  # Simplificado
                'etf_return': self._calculate_etf_return(hist),
                'liquidity_score': liquidity_score,
                'cost_score': cost_score,
                'tracking_score': tracking_score,
                'overall_score': 0
            }
            
            return result
            
        except Exception as e:
            logger.error(f"Error fetching metrics for {symbol}: {e}")
            return None
    
    def fetch_historical_data(self, symbol, period="3mo"):
        """Fetch historical price data con mejor manejo de errores"""
        try:
            ticker = yf.Ticker(symbol)
            hist = ticker.history(period=period)
            
            if hist.empty:
                logger.warning(f"No historical data for {symbol}")
                return []
            
            data = []
            for date, row in hist.iterrows():
                # Validar datos
                if pd.isna(row['Open']) or pd.isna(row['Close']):
                    continue
                    
                data.append({
                    'symbol': symbol,
                    'date': date.to_pydatetime(),
                    'open': float(row['Open']),
                    'high': float(row['High']),
                    'low': float(row['Low']),
                    'close': float(row['Close']),
                    'volume': int(row['Volume']) if not pd.isna(row['Volume']) else 0
                })
            
            return data
        except Exception as e:
            logger.error(f"Error fetching historical data for {symbol}: {e}")
            return []
    
    def fetch_all_etfs(self, etf_dict, max_workers=3):
        """Fetch all ETFs con control de concurrencia"""
        all_symbols = []
        for provider, symbols in etf_dict.items():
            all_symbols.extend(symbols)
        
        logger.info(f"Fetching data for {len(all_symbols)} ETFs")
        
        etf_info_list = []
        etf_metrics_list = []
        historical_data_list = []
        
        # Limitar workers para no sobrecargar la API
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            # Fetch basic info
            future_to_symbol = {
                executor.submit(self.fetch_etf_info_yahoo, symbol): symbol 
                for symbol in all_symbols
            }
            
            for future in as_completed(future_to_symbol):
                result = future.result()
                if result:
                    etf_info_list.append(result)
                    logger.debug(f"Fetched info for {result['symbol']}")
            
            # Pequeña pausa para evitar rate limiting
            time.sleep(1)
            
            # Fetch current metrics
            future_to_symbol = {
                executor.submit(self.fetch_current_metrics, symbol): symbol 
                for symbol in all_symbols
            }
            
            for future in as_completed(future_to_symbol):
                result = future.result()
                if result:
                    etf_metrics_list.append(result)
            
            # Fetch historical data (solo para los que tenemos info)
            time.sleep(1)
            future_to_symbol = {
                executor.submit(self.fetch_historical_data, symbol): symbol 
                for symbol in all_symbols[:10]  # Limitar históricos para no sobrecargar
            }
            
            for future in as_completed(future_to_symbol):
                result = future.result()
                if result:
                    historical_data_list.extend(result)
        
        # Calcular scores overall
        etf_metrics_list = self._calculate_overall_scores(etf_metrics_list)
        
        logger.info(f"Successfully fetched: {len(etf_info_list)} ETFs info, "
                   f"{len(etf_metrics_list)} metrics, "
                   f"{len(historical_data_list)} historical points")
        
        return etf_info_list, etf_metrics_list, historical_data_list
    
    def _calculate_overall_scores(self, metrics_list):
        """Calculate normalized overall scores"""
        if not metrics_list:
            return metrics_list
        
        from config import Config
        
        # Extraer scores
        liquidity_scores = [m['liquidity_score'] for m in metrics_list]
        cost_scores = [m['cost_score'] for m in metrics_list]
        tracking_scores = [m['tracking_score'] for m in metrics_list]
        
        # Normalizar scores entre 0 y 1
        def normalize(scores):
            if not scores:
                return scores
            min_score = min(scores)
            max_score = max(scores)
            if max_score == min_score:
                return [0.5 for _ in scores]
            return [(s - min_score) / (max_score - min_score) for s in scores]
        
        norm_liquidity = normalize(liquidity_scores)
        norm_cost = normalize(cost_scores)
        norm_tracking = normalize(tracking_scores)
        
        # Calcular overall score con pesos
        weights = Config.RANKING_WEIGHTS
        for i, metric in enumerate(metrics_list):
            metric['overall_score'] = (
                norm_liquidity[i] * weights['liquidity'] +
                norm_cost[i] * weights['expense_ratio'] +
                norm_tracking[i] * weights['tracking_error']
            )
        
        # Ordenar por score
        metrics_list.sort(key=lambda x: x['overall_score'], reverse=True)
        
        return metrics_list
    
    def _calculate_liquidity_score(self, volume, avg_volume):
        """Calculate liquidity score basado en volumen"""
        volume_to_use = max(volume, avg_volume)
        
        if volume_to_use > 5_000_000:
            return 1.0
        elif volume_to_use > 2_000_000:
            return 0.9
        elif volume_to_use > 1_000_000:
            return 0.8
        elif volume_to_use > 500_000:
            return 0.7
        elif volume_to_use > 200_000:
            return 0.6
        elif volume_to_use > 100_000:
            return 0.5
        elif volume_to_use > 50_000:
            return 0.4
        elif volume_to_use > 20_000:
            return 0.3
        elif volume_to_use > 10_000:
            return 0.2
        else:
            return 0.1
    
    def _calculate_cost_score(self, info):
        """Calculate cost score basado en expense ratio"""
        expense_ratio = info.get('annualReportExpenseRatio', 
                                info.get('annualHoldingsTurnover', 1))
        
        if expense_ratio <= 0.03:  # 0.03%
            return 1.0
        elif expense_ratio <= 0.05:
            return 0.95
        elif expense_ratio <= 0.10:
            return 0.9
        elif expense_ratio <= 0.15:
            return 0.85
        elif expense_ratio <= 0.20:
            return 0.8
        elif expense_ratio <= 0.30:
            return 0.7
        elif expense_ratio <= 0.40:
            return 0.6
        elif expense_ratio <= 0.50:
            return 0.5
        elif expense_ratio <= 0.75:
            return 0.3
        else:
            return 0.1
    
    def _calculate_tracking_score(self, info, tracking_error):
        """Calculate tracking score combinando AUM y tracking error"""
        aum = info.get('totalAssets', 0)
        
        # Score basado en AUM
        if aum > 50e9:  # > $50B
            aum_score = 1.0
        elif aum > 20e9:
            aum_score = 0.95
        elif aum > 10e9:
            aum_score = 0.9
        elif aum > 5e9:
            aum_score = 0.85
        elif aum > 2e9:
            aum_score = 0.8
        elif aum > 1e9:
            aum_score = 0.7
        elif aum > 500e6:
            aum_score = 0.6
        elif aum > 100e6:
            aum_score = 0.5
        else:
            aum_score = 0.3
        
        # Score basado en tracking error (menor es mejor)
        if tracking_error <= 0.01:
            te_score = 1.0
        elif tracking_error <= 0.02:
            te_score = 0.9
        elif tracking_error <= 0.03:
            te_score = 0.8
        elif tracking_error <= 0.05:
            te_score = 0.7
        elif tracking_error <= 0.10:
            te_score = 0.5
        else:
            te_score = 0.3
        
        # Combinar scores (70% AUM, 30% tracking error)
        return aum_score * 0.7 + te_score * 0.3
    
    def _calculate_tracking_error_simplified(self, ticker, hist):
        """Calculate simplified tracking error"""
        if hist.empty or len(hist) < 20:
            return 0.03  # Default moderado
        
        # Calcular volatilidad como proxy del tracking error
        returns = hist['Close'].pct_change().dropna()
        if len(returns) > 0:
            return min(returns.std() * np.sqrt(252), 0.15)  # Anualizado, máximo 15%
        return 0.03
    
    def _extract_provider(self, name):
        """Extract provider from ETF name"""
        providers = {
            'Vanguard': 'Vanguard',
            'iShares': 'BlackRock',
            'BlackRock': 'BlackRock',
            'SPDR': 'State Street',
            'State Street': 'State Street',
            'Invesco': 'Invesco',
            'Schwab': 'Schwab',
            'Fidelity': 'Fidelity',
            'ProShares': 'ProShares',
            'Direxion': 'Direxion',
            'ARK': 'ARK Invest',
            'Global X': 'Global X',
            'VanEck': 'VanEck',
            'WisdomTree': 'WisdomTree',
            'First Trust': 'First Trust'
        }
        
        name_lower = name.lower()
        for key, provider in providers.items():
            if key.lower() in name_lower:
                return provider
        return 'Other'
    
    def _determine_replication(self, info):
        """Determine replication method from available info"""
        # Intentar determinar por el nombre o descripción
        name = info.get('longName', '').lower()
        
        if 'synthetic' in name or 'swap' in name:
            return 'Synthetic'
        elif 'optimized' in name or 'sampling' in name:
            return 'Optimized Sampling'
        else:
            return 'Physical (Full Replication)'
    
    def _calculate_etf_return(self, hist):
        """Calculate ETF return over period"""
        if hist.empty or len(hist) < 2:
            return 0
        return (hist['Close'].iloc[-1] - hist['Close'].iloc[0]) / hist['Close'].iloc[0]
    
    def _parse_date(self, timestamp):
        """Parse timestamp to datetime"""
        if timestamp and isinstance(timestamp, (int, float)):
            try:
                return datetime.fromtimestamp(timestamp)
            except:
                return None
        return None