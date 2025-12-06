import json
from typing import List, Dict, Any

def generate_report(log_data: List[Dict[str, Any]], output_path: str | None):
    """Scrive il log delle operazioni in un file JSON."""
    
    if not output_path:
        print("⏭️ Report non generato: nessun percorso specificato.")
        return

    print(f"\n📝 Generazione report in: {output_path}...")
    
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            # Usiamo indent=4 per rendere il JSON leggibile
            json.dump(log_data, f, indent=4)
        print("✅ Report JSON generato con successo.")
    except Exception as e:
        print(f"❌ Errore durante la generazione del report: {e}")