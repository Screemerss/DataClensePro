import argparse
import os
import sys

# Importazione dei moduli
from file_handler import clean_directory 
# Assicurati che il file report_generator.py sia presente
from report_generator import generate_report 

# La funzione che gestirà l'analisi degli argomenti CLI
def parse_args():
    """Analizza gli argomenti passati dalla riga di comando."""
    parser = argparse.ArgumentParser(
        description="DataClensePro: Strumento di organizzazione file intelligente."
    )
    
    # Argomento Obbligatorio: --path / -p
    parser.add_argument(
        '--path', '-p',
        required=True,
        type=str,
        help="La directory principale da pulire e organizzare (es. /home/user/Download)."
    )
    
    # Argomento Opzionale: --dry-run
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help="Modalità di simulazione: mostra cosa farebbe lo script senza modificare i file."
    )

    # Argomento Opzionale: --report / -r
    parser.add_argument(
        '--report', '-r',
        type=str,
        default=None,
        help="Percorso e nome file per salvare il report delle operazioni (es. report.json)."
    )
    
    return parser.parse_args()

# La funzione principale dello script
def main():
    args = parse_args()
    target_path = args.path
    
    # --- LOGICA DI CONVALIDA ---
    if not os.path.exists(target_path):
        print(f"❌ Errore critico: Il percorso specificato '{target_path}' non esiste.")
        sys.exit(1)
        
    if not os.path.isdir(target_path):
        print(f"❌ Errore critico: '{target_path}' non è una directory. Specificare una cartella.")
        sys.exit(1)
        
    # --- Avvio ---
    print("--------------------------------------")
    print(f"✅ DataClensePro avviato nella directory: {target_path}")
    
    if args.dry_run:
        print("⚠️ MODALITÀ DRY-RUN: Nessuna modifica verrà applicata ai file.")
    
    # 💥 INVOCAZIONE DELLA LOGICA DI PULIZIA (Fase 2/3)
    operation_log = clean_directory(target_path, args.dry_run, args.report)
    
    # 💥 GENERAZIONE DEL REPORT (Fase 4)
    generate_report(operation_log, args.report)

if __name__ == "__main__":
    main()