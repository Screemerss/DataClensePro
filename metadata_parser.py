# Contenuto di metadata_parser.py

import os
from datetime import datetime
from typing import Tuple

def get_file_timestamp(filepath: str) -> str:
    """Restituisce il timestamp di ultima modifica del file nel formato YYYYMMDD_HHMMSS."""
    try:
        timestamp = os.path.getmtime(filepath)
        return datetime.fromtimestamp(timestamp).strftime('%Y%m%d_%H%M%S')
    except Exception:
        # Fallback alla data/ora attuale in caso di errore
        return datetime.now().strftime('%Y%m%d_%H%M%S')

def rename_by_metadata(original_filepath: str, dest_folder_path: str, ext: str) -> Tuple[str, str]:
    """
    Rinomina un file basandosi sui metadati (data di modifica).
    Restituisce il nome suggerito e il percorso completo.
    """
    
    ext = ext.lower()
    base_name = os.path.basename(original_filepath)
    suggested_name = base_name # Nome di default (se non rinominato)
    
    # Applichiamo la rinominazione solo a tipi di file che beneficiano di un timestamp
    if ext in ['.jpg', '.jpeg', '.png', '.pdf']:
        
        timestamp_str = get_file_timestamp(original_filepath)
        
        # Genera il nuovo nome suggerito (es. "FILE_20241206_143032.jpg")
        suggested_name = f"FILE_{timestamp_str}{ext}"
        
    final_path = os.path.join(dest_folder_path, suggested_name)
    
    # Gestione Conflitti per il nome suggerito (se esiste già)
    if os.path.exists(final_path):
        counter = 1
        name_without_ext, ext = os.path.splitext(suggested_name)
        
        # Trova un nome unico: FILE_2024..._1.jpg, FILE_2024..._2.jpg, ecc.
        while True:
            unique_name = f"{name_without_ext}_{counter}{ext}"
            unique_path = os.path.join(dest_folder_path, unique_name)
            if not os.path.exists(unique_path):
                suggested_name = unique_name
                final_path = unique_path
                break
            counter += 1
            
    return suggested_name, final_path