Waven — Libreria Musicale Personale

Waven è un'applicazione web locale sviluppata in Python e Flask con database SQLite3 e interfaccia personalizzata in HTML5, CSS3 e JavaScript. Il progetto permette a un singolo utente di gestire e monitorare lo stato di produzione dei propri brani musicali.

# Funzionalità principali

Gestione completa dei brani (CRUD): aggiunta, visualizzazione, modifica ed eliminazione delle canzoni salvate nel database locale waven.db.

Metadati dei brani: ogni canzone memorizza titolo, BPM, tonalità, genere e stato di avanzamento.

Stati di produzione: gestione tramite la tupla immutabile ("Da iniziare", "In lavorazione", "Mixing", "Completata"), con contatori dedicati nella barra laterale e filtro rapido al clic.

Ricerca e filtri combinati: ricerca testuale per titolo e filtri tramite menu a tendina per BPM, tonalità, genere e stato.

Avanzamento libreria: barra di progresso dinamica calcolata in tempo reale in base alla percentuale di brani in stato Completata.

Tema Chiaro / Scuro: pulsante nella sidebar per alternare modalità chiara e scura con salvataggio della preferenza nel browser tramite localStorage.

# Struttura del progetto

Waven_test/
├── app.py               # Backend Flask: route web, filtri e operazioni CRUD
├── database.py          # Connessione SQLite, classi OOP e funzioni sul database
├── waven.db             # Database SQLite (generato automaticamente al primo avvio)
├── .gitignore           # File di esclusione per Git (waven.db, __pycache__/, *.pyc)
├── README.md            # Documentazione del progetto
├── templates/
│   └── index.html       # Template Jinja2 dell'interfaccia principale
└── static/
    ├── style.css        # Stile dell'interfaccia e variabili CSS per tema chiaro/scuro
    └── script.js        # Gestione tema e compilazione dinamica del form in modifica


# Architettura e concetti applicati

Il progetto applica i principali costrutti della programmazione in Python senza l'uso di ORM esterni o API REST:

Programmazione a Oggetti (OOP) ed Ereditarietà (database.py):

Libreria: classe base comune per gli elementi salvati nel database.

Utente(Libreria): rappresenta l'utente proprietario della libreria musicale.

Canzone(Libreria): rappresenta il singolo brano associato all'utente tramite chiave esterna (user_id), con validazione dello stato.

Strutture dati e controllo di flusso: utilizzo di tuple (STATI_CANZONE), liste, dizionari (statistiche e filtri), funzioni modulari, selezione e iterazione.

Database relazionale (waven.db): due tabelle (utenti e canzoni) collegate da una relazione 1-a-molti (FOREIGN KEY (user_id) REFERENCES utenti (id)). Al primo avvio il sistema crea automaticamente il database con un utente predefinito e zero brani iniziali.

# Requisiti e installazione

Python 3.x (con modulo sqlite3 incluso nella libreria standard)

Flask 


# Avvio su Windows

Aprire il terminale nella cartella del progetto:

cd Waven_test


Installare Flask (se non già presente):

py -m pip install flask


Avviare l'applicazione evitando la creazione della cartella __pycache__:

py -B app.py


Aprire il browser all'indirizzo:

http://127.0.0.1:28


# Avvio su Linux

Aprire il terminale nella cartella del progetto:

cd Waven_test


Installare Flask:

sudo apt update && sudo apt install -y python3-flask


(In alternativa, tramite ambiente virtuale: python3 -m venv .venv && source .venv/bin/activate && pip install flask)

Avviare l'applicazione (su Linux le porte inferiori a 1024 come la 28 richiedono i privilegi di amministratore):

sudo python3 -B app.py


(Oppure modifica PORTA_LOCALE = 5000 in fondo a app.py per avviare senza sudo con python3 -B app.py.)

Aprire il browser all'indirizzo:

http://127.0.0.1:28
