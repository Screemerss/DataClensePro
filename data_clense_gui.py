import customtkinter as ctk
import tkinter.filedialog as filedialog
import sys
from io import StringIO
import os

# Importa le nostre funzioni di logica del core
from file_handler import clean_directory
from report_generator import generate_report

# --- CLASSE PER IL REINDIRIZZAMENTO DELL'OUTPUT (Compito 3) ---
class TextRedirector(object):
    """Reindirizza l'output di print() a un widget Textbox."""
    def __init__(self, widget):
        self.widget = widget

    def write(self, text):
        # Inserisce il testo alla fine del widget
        self.widget.insert(ctk.END, text)
        # Assicura che la vista scorra verso il basso
        self.widget.see(ctk.END)

    def flush(self):
        # Necessario per la compatibilità con sys.stdout
        pass

# --- CLASSE PRINCIPALE DELLA GUI ---
class DataClenseProApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Impostazioni Base della Finestra
        self.title("DataClensePro - Organizzatore Intelligente")
        self.geometry("600x650")
        ctk.set_appearance_mode("Dark")

        # Configurazione della Griglia (layout)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1) # Rende il Textbox espandibile

        # --- SEZIONE 1: SELEZIONE CARTELLA (Compito 2) ---
        
        # Etichetta e Campo di Testo per il Percorso
        self.path_label = ctk.CTkLabel(self, text="Cartella da Pulire:", anchor="w")
        self.path_label.grid(row=0, column=0, padx=20, pady=(20, 0), sticky="ew")
        
        self.path_entry = ctk.CTkEntry(self, placeholder_text="Seleziona la tua cartella Download...")
        self.path_entry.grid(row=1, column=0, padx=20, pady=5, sticky="ew")

        # Pulsante Sfoglia
        self.browse_button = ctk.CTkButton(self, text="Sfoglia...", command=self.browse_folder)
        self.browse_button.grid(row=1, column=1, padx=(0, 20), pady=5)
        
        # --- SEZIONE 2: CONTROLLI E AZIONI ---
        
        # Checkbox Dry-Run
        self.dry_run_check = ctk.CTkCheckBox(self, text="Modalità Dry-Run (Simulazione)", onvalue=True, offvalue=False)
        self.dry_run_check.grid(row=2, column=0, padx=20, pady=(10, 5), sticky="w")
        
        # Pulsante Esegui
        self.run_button = ctk.CTkButton(self, text="🚀 Pulisci Ora! (Esegui)", command=self.run_clense, fg_color="green")
        self.run_button.grid(row=3, column=0, columnspan=2, padx=20, pady=10, sticky="ew")
        
        # Campo per il Report (opzionale)
        self.report_entry = ctk.CTkEntry(self, placeholder_text="Nome Report (opzionale, es. report.json)")
        self.report_entry.grid(row=4, column=0, padx=20, pady=5, sticky="ew")
        
        # --- SEZIONE 3: OUTPUT LOG (Compito 2) ---
        
        self.log_textbox = ctk.CTkTextbox(self, wrap="word", height=200)
        self.log_textbox.grid(row=5, column=0, columnspan=2, padx=20, pady=(10, 20), sticky="nsew")
        
        # Reindirizza sys.stdout al nostro widget
        sys.stdout = TextRedirector(self.log_textbox)


    def browse_folder(self):
        """Apre la finestra di dialogo per selezionare una cartella."""
        folder_selected = filedialog.askdirectory()
        if folder_selected:
            self.path_entry.delete(0, ctk.END)
            self.path_entry.insert(0, folder_selected)

    def run_clense(self):
        """Esegue la logica di DataClensePro."""
        target_path = self.path_entry.get()
        dry_run = self.dry_run_check.get()
        report_file = self.report_entry.get()
        
        # 1. Validazione base
        if not os.path.isdir(target_path):
            print("❌ Errore: Percorso non valido o non selezionato.")
            return
            
        # 2. Pulizia del log precedente
        self.log_textbox.delete("1.0", ctk.END)
        print("--------------------------------------")
        print(f"✅ DataClensePro avviato su: {target_path}")
        
        try:
            # 3. Chiamata alla nostra logica CORE
            operation_log = clean_directory(target_path, dry_run, report_file)
            
            # 4. Generazione del Report
            if report_file:
                generate_report(operation_log, os.path.join(target_path, report_file))
            else:
                generate_report(operation_log, None) # Chiama generate_report con output_path=None
                
        except Exception as e:
            print(f"❌ Errore critico non gestito: {e}")
            import traceback
            traceback.print_exc(file=sys.stdout) # Stampa il traceback nel logbox


if __name__ == "__main__":
    app = DataClenseProApp()
    app.mainloop()