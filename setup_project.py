# setup_project.py

import os
import sys

def create_file(path, content):
    """Create a file with the given content"""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"✓ Creado: {path}")

def main():
    """Create all necessary files"""
    
    print("="*60)
    print("CREANDO ESTRUCTURA DEL PROYECTO")
    print("="*60)
    
    # Crear __init__.py files
    create_file("data_collection/__init__.py", 
                'from .etf_list import COMPLETE_ETF_LIST\ntry:\n    from .enhanced_scraper import EnhancedETFScraper\nexcept ImportError:\n    pass\n')
    
    create_file("database/__init__.py", 
                'from .models import ETFInfo, ETFMetrics, HistoricalData, init_database\nfrom .db_manager import DatabaseManager\n')
    
    create_file("dashboard/__init__.py", 
                '# Dashboard package\n')
    
    print("\n" + "="*60)
    print("ESTRUCTURA CREADA EXITOSAMENTE")
    print("="*60)
    print("\nArchivos creados. Ahora ejecuta:")
    print("python run_dynamic.py")

if __name__ == "__main__":
    main()