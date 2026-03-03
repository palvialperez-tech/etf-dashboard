# scheduled_updates.py

import schedule
import time
from dynamic_ranking import DynamicETFRanker
from dashboard.app import app
import threading
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def run_updates():
    """Run the ranking update"""
    logger.info("🔄 Ejecutando actualización programada de rankings...")
    ranker = DynamicETFRanker()
    ranker.update_rankings()
    logger.info("✅ Actualización completada")

def run_dashboard():
    """Run the dashboard"""
    logger.info("🚀 Iniciando dashboard...")
    app.run_server(debug=False, host='0.0.0.0', port=8050)

def main():
    """Main function with scheduled updates"""
    
    # Run initial update
    logger.info("📊 ETF DYNAMIC RANKING SYSTEM")
    logger.info("="*50)
    logger.info("Por: Patricio Alvial")
    logger.info(f"Año: {datetime.now().year}")
    logger.info("="*50)
    
    # Run initial update
    run_updates()
    
    # Schedule daily updates at 2 AM
    schedule.every().day.at("02:00").do(run_updates)
    
    # Also update on weekdays at 10 AM (after market open)
    schedule.every().monday.at("10:00").do(run_updates)
    schedule.every().tuesday.at("10:00").do(run_updates)
    schedule.every().wednesday.at("10:00").do(run_updates)
    schedule.every().thursday.at("10:00").do(run_updates)
    schedule.every().friday.at("10:00").do(run_updates)
    
    logger.info("⏰ Actualizaciones programadas: 2:00 AM diario y 10:00 AM días de semana")
    
    # Start dashboard in a separate thread
    dashboard_thread = threading.Thread(target=run_dashboard, daemon=True)
    dashboard_thread.start()
    
    # Keep running the scheduler
    try:
        while True:
            schedule.run_pending()
            time.sleep(60)  # Check every minute
    except KeyboardInterrupt:
        logger.info("\n👋 Sistema detenido por el usuario")
        logger.info(f"Gracias por usar ETF Dynamic Ranking")
        logger.info(f"Patricio Alvial © {datetime.now().year}")

if __name__ == "__main__":
    from datetime import datetime
    main()