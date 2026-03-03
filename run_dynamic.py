# run_dynamic.py

import subprocess
import sys
import time
import logging
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def print_header():
    """Print header"""
    print("\n" + "="*70)
    print("ETF DYNAMIC RANKING SYSTEM")
    print("="*70)
    print(f"Por: Patricio Alvial")
    print(f"© {datetime.now().year} - Todos los derechos reservados")
    print("="*70 + "\n")

def main():
    """Main execution"""
    print_header()
    
    # Step 1: Update rankings
    logger.info("📡 Paso 1: Actualizando rankings de ETFs...")
    try:
        from dynamic_ranking import DynamicETFRanker
        ranker = DynamicETFRanker()
        ranker.update_rankings()
    except Exception as e:
        logger.error(f"Error en actualización: {e}")
        logger.info("Usando datos existentes...")
    
    # Step 2: Show statistics
    logger.info("\n📊 Paso 2: Estadísticas de la base de datos...")
    try:
        from database.db_manager import DatabaseManager
        db = DatabaseManager()
        df = db.get_top_etfs(limit=100)
        if not df.empty:
            print(f"\nTotal ETFs en base de datos: {len(df)}")
            print(f"Proveedores representados: {df['provider'].nunique()}")
            print(f"Categorías representadas: {df['category'].nunique()}")
            print(f"Mejor puntaje global: {df['overall_score'].max():.3f}")
    except Exception as e:
        logger.error(f"Error obteniendo estadísticas: {e}")
    
    # Step 3: Start dashboard
    logger.info("\n🚀 Paso 3: Iniciando dashboard...")
    print("\n" + "="*70)
    print("DASHBOARD DISPONIBLE EN: http://localhost:8050")
    print("Presiona Ctrl+C para detener el dashboard")
    print("="*70 + "\n")
    
    try:
        from dashboard.app import app
        app.run_server(debug=False, host='0.0.0.0', port=8050)
    except KeyboardInterrupt:
        print("\n\n" + "="*70)
        print("👋 Dashboard detenido")
        print(f"Gracias por usar ETF Dynamic Ranking System")
        print(f"Patricio Alvial © {datetime.now().year}")
        print("="*70)
    except Exception as e:
        logger.error(f"Error iniciando dashboard: {e}")

if __name__ == "__main__":
    main()