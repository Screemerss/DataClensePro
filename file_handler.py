import os
import shutil
import traceback
from typing import Dict, List, Any

# Importazione disattivata per il test, ma lascio la definizione qui
from metadata_parser import rename_by_metadata 

# Dizionario di Mappatura per le Categorie
FILE_CATEGORIES: Dict[str, str] = {
    '.jpg': 'IMMAGINI', '.jpeg': 'IMMAGINI', '.png': 'IMMAGINI', '.gif': 'IMMAGINI', '.heic': 'IMMAGINI', '.webp': 'IMMAGINI',
    '.doc': 'DOCUMENTI', '.docx': 'DOCUMENTI', '.pdf': 'DOCUMENTI', '.txt': 'DOCUMENTI', '.rtf': 'DOCUMENTI',
    '.xlsx': 'DATI_E_FOGLI', '.csv': 'DATI_E_FOGLI', '.json': 'DATI_E_FOGLI', '.db': 'DATI_E_FOGLI', '.xml': 'DATI_E_FOGLI',
    '.zip': 'ARCHIVI_COMPRESSI', '.rar': 'ARCHIVI_COMPRESSI', '.7z': 'ARCHIVI_COMPRESSI',
    '.mp4': 'VIDEO', '.mov': 'VIDEO', '.avi': 'VIDEO', '.mkv': 'VIDEO',
    '.exe': 'PROGRAMMI_E_SETUP', '.msi': 'PROGRAMMI_E_SETUP',
    '.py': 'CODICE', '.js': 'CODICE', '.html': 'CODICE', '.css': 'CODICE',
}

def get_destination_folder(file_extension: str) -> str:
    return FILE_CATEGORIES.get(file_extension.lower(), 'ALTRO_NON_CLASSIFICATO')

def clean_directory(target_path: str, dry_run: bool, report_file: str | None) -> List[Dict[str, Any]]:
    log: List[Dict[str, Any]] = []
    file_count = 0 
    
    print(f"\n🚀 Inizio scansione e pulizia in: {target_path}")

    # Utilizziamo un singolo try...except per catturare errori critici di I/O sulla scansione
    try:
        for entry in os.scandir(target_path):
            
            # Filtra solo i file non nascosti
            if entry.is_file() and not entry.name.startswith('.'):
                
                file_count += 1
                original_path = entry.path
                file_name, file_extension = os.path.splitext(entry.name)
                
                # 1. Determinazione della cartella di destinazione
                dest_folder_name = get_destination_folder(file_extension)
                dest_folder_path = os.path.join(target_path, dest_folder_name)
                
                # 2. Percorso finale (Usa la logica base, visto che metadata_parser è commentato)
                new_file_name = entry.name
                final_dest_path = os.path.join(dest_folder_path, new_file_name)

                # Dati per il log
                action_data = {
                    'file_name': entry.name,
                    'new_name': new_file_name,
                    'original_path': original_path,
                    'dest_folder': dest_folder_name,
                    'new_path': final_dest_path,
                    'status': 'SKIPPED_DRY_RUN',
                    'error': None
                }
                
                if dry_run:
                    # Output Dry-Run
                    print(f"[DRY-RUN] Sposterà: '{entry.name}' -> '{dest_folder_name}/{new_file_name}'")
                    log.append(action_data)
                    continue
                
                # --- Azione Live ---
                try:
                    os.makedirs(dest_folder_path, exist_ok=True)
                    shutil.move(original_path, final_dest_path)
                    
                    print(f"   [SPOSTATO] '{entry.name}' -> '{dest_folder_name}/'")
                    action_data['status'] = 'SUCCESS'

                except Exception as e:
                    # Gestione Errori su singolo file (Permessi, I/O, ecc.)
                    print(f"   [ERRORE] Impossibile processare '{entry.name}': {e}")
                    action_data['status'] = 'FAILURE'
                    action_data['error'] = str(e)

                log.append(action_data)
        
    except Exception as e: 
        # CATTURA ERRORE CRITICO sulla scansione
        print(f"❌ ERRORE CRITICO DURANTE LA SCANSIONE: {e}") 
        traceback.print_exc()
        
    # Messaggio di Riepilogo
    print(f"\n🔎 Trovati {file_count} file da processare.") 
    print("✅ Scansione e operazioni completate.")
    return log