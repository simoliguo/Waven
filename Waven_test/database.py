import os
import sqlite3

# Definisco nome database locale (viene creato se NON presente)
DB_FILE = "waven.db"

# Stati di sviluppo della canzone
STATI_CANZONE = ("Da iniziare", "In lavorazione", "Mixing", "Completata")

# Creazione classe Libreria 
class Libreria:
    def __init__(self, record_id):
        self.id = record_id

# Creazione classe Utente, eredita da Libreria 
class Utente(Libreria):
    def __init__(self, utente_id, nome, email=""):
        super().__init__(utente_id)
        self.nome = nome
        self.email = email

# Creazione classe Canzone, eredita da Libreria 
class Canzone(Libreria):
    def __init__(self, canzone_id, user_id, titolo, bpm, chiave, genere, stato):
        super().__init__(canzone_id)
        self.canzone_id = canzone_id
        self.user_id = user_id
        self.titolo = titolo
        self.bpm = bpm
        self.chiave = chiave
        self.genere = genere

        # Controllo he lo stato_canzone appartenga alla tupla STATI_CANZONE
        if stato in STATI_CANZONE:
            self.stato = stato
        else:
            self.stato = STATI_CANZONE[0]

# Funzione con cui verifico sul disco la presenza del database
def verifica_file_db():
    return os.path.exists(DB_FILE)

# Funzione che restituisce la connessione a database
def get_connessione():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

# Funzione che crea le tabelle a database con utente e canzoni 
def inizializza_db():
    conn = get_connessione()
    cursore = conn.cursor()

    cursore.execute("""
        CREATE TABLE IF NOT EXISTS utenti (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT
        )
    """)

    cursore.execute("""
        CREATE TABLE IF NOT EXISTS canzoni (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            titolo TEXT NOT NULL,
            bpm INTEGER NOT NULL,
            chiave TEXT NOT NULL,
            genere TEXT NOT NULL,
            stato TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES utenti (id)
        )
    """)

    # Dichiarazione utente 
    cursore.execute(
        "INSERT INTO utenti (nome, email) VALUES (?, ?)",
        ("Simone", "simone@waven.local")
    )

    conn.commit()
    conn.close()

# Funzione che restituisce l'utente presente nel database 
def ottieni_utente_unico():
    conn = get_connessione()
    riga = conn.execute("SELECT * FROM utenti ORDER BY id ASC LIMIT 1").fetchone()
    conn.close()

    if riga is not None:
        return Utente(riga["id"], riga["nome"], riga["email"])
    return Utente(1, "Simone", "simone@waven.local")

# Funzione che restituisce le canzoni associate all'utente
def ottieni_canzoni_utente(user_id):
    conn = get_connessione()
    righe = conn.execute(
        "SELECT * FROM canzoni WHERE user_id = ? ORDER BY id DESC",
        (user_id,)
    ).fetchall()
    conn.close()

    canzoni = []
    for riga in righe:
        brano = Canzone(
            riga["id"],
            riga["user_id"],
            riga["titolo"],
            riga["bpm"],
            riga["chiave"],
            riga["genere"],
            riga["stato"],
        )
        canzoni.append(brano)
    return canzoni

# Funzione che verifica lo stato delle canzoni presenti a database
def verifica_stato(canzoni):
    conteggi = {
        "totale": len(canzoni),
        "Da iniziare": 0,
        "In lavorazione": 0,
        "Mixing": 0,
        "Completata": 0,
    }

    for brano in canzoni:
        if brano.stato in conteggi:
            conteggi[brano.stato] += 1

    return conteggi