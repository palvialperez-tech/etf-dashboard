# run_step_by_step.py

import subprocess
import sys
import time
import os

def print_step(step, message):
    """Print a formatted step message"""
    print("\n" + "="*60)
    print(f" PASO {step}: {message}")
    print("="*60)

def run_command(command, description):
    """Run a command and print output"""
    print(f"\n▶ {description}...")
    result = subprocess.run(command, shell=True)
    return result.returncode == 0

def main():
    """Run the project step by step"""
    
    print("\n" + "="*60)
    print("ETF DYNAMIC RANKING SYSTEM - INSTALACIÓN")
    print("="*60)
    print("Por: Patricio Alvial")
    print("="*60 + "\n")
    
    # Step 1: Create project structure
    print_step(1, "Creando estructura del proyecto")
    if not run_command("python setup_project.py", "Setup"):
        print("✗ Error creando estructura")
        return
    
    time.sleep(1)
    
    # Step 2: Check database
    print_step(2, "Verificando base de datos")
    print("\nAsegúrate de que PostgreSQL está corriendo")
    input("Presiona Enter cuando PostgreSQL esté listo...")
    
    # Step 3: Initialize database
    print_step(3, "Inicializando base de datos")
    if os.path.exists("init_db.py"):
        run_command("python init_db.py", "Inicializando tablas")
    
    time.sleep(1)
    
    # Step 4: Update rankings
    print_step(4, "Actualizando rankings (esto puede tomar varios minutos)")
    print("Obteniendo datos de más de 150 ETFs...")
    if not run_command("python dynamic_ranking.py", "Actualizando rankings"):
        print("\n⚠ Usando datos de muestra en su lugar...")
        if os.path.exists("populate_sample_data.py"):
            run_command("python populate_sample_data.py", "Datos de muestra")
    
    time.sleep(1)
    
    # Step 5: Start dashboard
    print_step(5, "Iniciando dashboard")
    print("\n" + "="*60)
    print("✅ DASHBOARD DISPONIBLE EN: http://localhost:8050")
    print("="*60)
    print("Presiona Ctrl+C para detener\n")
    
    try:
        from dashboard.app import app
        app.run_server(debug=False, host='0.0.0.0', port=8050)
    except KeyboardInterrupt:
        print("\n\n" + "="*60)
        print("👋 Dashboard detenido")
        print(f"Gracias por usar ETF Dynamic Ranking System")
        print(f"Patricio Alvial © 2026")
        print("="*60)
    except Exception as e:
        print(f"\n✗ Error: {e}")
        print("\nEjecuta los siguientes comandos manualmente:")
        print("1. python dynamic_ranking.py")
        print("2. python -c \"from dashboard.app import app; app.run_server(debug=False, host='0.0.0.0', port=8050)\"")

if __name__ == "__main__":
    main()