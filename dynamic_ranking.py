# dynamic_ranking.py

from data_collection.enhanced_scraper import EnhancedETFScraper
from data_collection.etf_list import get_etf_statistics
from database.db_manager import DatabaseManager
from datetime import datetime
import logging
import time

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

class DynamicETFRanker:
    def __init__(self):
        self.scraper = EnhancedETFScraper(max_workers=3, delay_between_requests=2)
        self.db_manager = DatabaseManager()
    
    def update_rankings(self):
        """Update ETF rankings with fresh data"""
        logger.info("="*60)
        logger.info("INICIANDO ACTUALIZACIÓN DE RANKINGS")
        logger.info("="*60)
        
        # Get statistics
        stats = get_etf_statistics()
        logger.info(f"Total ETFs en lista: {stats['total_etfs']}")
        logger.info(f"Categorías: {stats['unique_categories']}")
        
        # Fetch fresh data
        logger.info("\n📡 Obteniendo datos actualizados...")
        etfs = self.scraper.fetch_all_etfs()
        
        if not etfs:
            logger.error("No se pudieron obtener datos")
            return
        
        # Save to database
        logger.info("\n💾 Guardando en base de datos...")
        self._save_to_database(etfs)
        
        # Show top 20
        self._show_top_20(etfs)
        
        logger.info("\n✅ Actualización completada")
    
    def _save_to_database(self, etfs):
        """Save ETFs to database"""
        # Save basic info
        info_list = []
        for etf in etfs:
            info_list.append({
                'symbol': etf['symbol'],
                'name': etf['name'],
                'provider': etf['provider'],
                'category': etf['category'],
                'expense_ratio': etf['expense_ratio'],
                'aum': etf['aum'],
                'dividend_yield': etf.get('dividend_yield', 0)
            })
        
        self.db_manager.save_etf_info(info_list)
        
        # Save metrics
        metrics_list = []
        for etf in etfs:
            metrics_list.append({
                'symbol': etf['symbol'],
                'date': datetime.now(),
                'price': etf['price'],
                'daily_volume': etf['daily_volume'],
                'avg_volume_30d': etf['avg_volume_30d'],
                'liquidity_score': etf['liquidity_score'],
                'cost_score': etf['cost_score'],
                'tracking_score': etf['tracking_score'],
                'overall_score': etf['overall_score']
            })
        
        self.db_manager.save_etf_metrics(metrics_list)
        
        logger.info(f"Guardados {len(info_list)} ETFs y {len(metrics_list)} métricas")
    
    def _show_top_20(self, etfs):
        """Display top 20 ETFs"""
        print("\n" + "="*80)
        print("🏆 TOP 20 ETFs POR PUNTAJE GLOBAL")
        print("="*80)
        
        for i, etf in enumerate(etfs[:20], 1):
            print(f"\n{i:2d}. {etf['symbol']} - {etf['name'][:60]}")
            print(f"   Provider: {etf['provider']} | Categoría: {etf['category']}")
            print(f"   Expense Ratio: {etf['expense_ratio']:.3f}% | AUM: ${etf['aum']:.1f}B")
            print(f"   Volumen: {etf['daily_volume']:,}")
            print(f"   Puntajes: Global={etf['overall_score']:.3f} "
                  f"(Liq={etf['liquidity_score']:.3f}, "
                  f"Cost={etf['cost_score']:.3f}, "
                  f"Track={etf['tracking_score']:.3f})")
        
        print("\n" + "="*80)

def main():
    """Main execution"""
    ranker = DynamicETFRanker()
    
    # Update rankings
    ranker.update_rankings()
    
    # Show database stats
    print("\n📊 ESTADÍSTICAS DE LA BASE DE DATOS")
    print("="*80)
    
    df = ranker.db_manager.get_top_etfs(limit=100)
    if not df.empty:
        print(f"Total ETFs en DB: {len(df)}")
        print(f"Proveedores: {df['provider'].nunique()}")
        print(f"Categorías: {df['category'].nunique()}")
        print(f"Rango de scores: {df['overall_score'].min():.3f} - {df['overall_score'].max():.3f}")
        
        print("\nTop 5 por proveedor:")
        for provider in df['provider'].value_counts().head().index:
            count = df['provider'].value_counts()[provider]
            print(f"  {provider}: {count} ETFs")

if __name__ == "__main__":
    main()