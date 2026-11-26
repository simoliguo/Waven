# importo le librerie
from flask import Flask, render_template, request, redirect, url_for
from database import (
    STATI_CANZONE,
    verifica_file_db,
    get_connessione,
    inizializza_db,
    ottieni_utente_unico,
    ottieni_canzoni_utente,
    verifica_stato,
)

app = Flask(__name__)

# Crea un database waven.db all'avvio del programma con 1 utente e 0 canzoni iniziali (se il file non è presente)
if not verifica_file_db():
    inizializza_db()

# Utilizzo i filtri della pagina per farmi restituire le canzoni che voglio in base agli attributi 
def costruisci_opzioni_filtri(canzoni):
    bpm_unici = []
    chiavi_uniche = []
    generi_unici = []

    for brano in canzoni:
        if brano.bpm not in bpm_unici:
            bpm_unici.append(brano.bpm)
        if brano.chiave not in chiavi_uniche:
            chiavi_uniche.append(brano.chiave)
        if brano.genere not in generi_unici:
            generi_unici.append(brano.genere)

    return {
        "bpm": sorted(bpm_unici),
        "chiavi": sorted(chiavi_uniche),
        "generi": sorted(generi_unici),
        "stati": STATI_CANZONE,
    }

# Controllo tutte le canzoni e verifico la presenza dei relativi attributi 
def filtra_canzoni(canzoni, filtri):
    risultato = []

    for brano in canzoni:
        valida = True

        if filtri["titolo"]:
            if filtri["titolo"].lower() not in brano.titolo.lower():
                valida = False

        if valida and filtri["bpm"]:
            if str(brano.bpm) != filtri["bpm"]:
                valida = False

        if valida and filtri["chiave"]:
            if brano.chiave != filtri["chiave"]:
                valida = False

        if valida and filtri["genere"]:
            if brano.genere != filtri["genere"]:
                valida = False

        if valida and filtri["stato"]:
            if brano.stato != filtri["stato"]:
                valida = False

        if valida:
            risultato.append(brano)

    return risultato

# Metodo Get per chiamare la pagina e restituire utente e canzoni
@app.route("/", methods=["GET"])
def index():
    utente = ottieni_utente_unico()
    tutte_canzoni = ottieni_canzoni_utente(utente.id)

    filtri = {
        "titolo": request.args.get("titolo", "").strip(),
        "bpm": request.args.get("bpm", "").strip(),
        "chiave": request.args.get("chiave", "").strip(),
        "genere": request.args.get("genere", "").strip(),
        "stato": request.args.get("stato", "").strip(),
    }

    canzoni_filtrate = filtra_canzoni(tutte_canzoni, filtri)

    stats = verifica_stato(tutte_canzoni)
    if stats["totale"] > 0:
        stats["percentuale"] = round((stats["Completata"] / stats["totale"]) * 100)
    else:
        stats["percentuale"] = 0

    opzioni = costruisci_opzioni_filtri(tutte_canzoni)

    canzone_in_modifica = None
    modifica_id = request.args.get("modifica_id", "").strip()
    if modifica_id.isdigit():
        for brano in tutte_canzoni:
            if brano.canzone_id == int(modifica_id):
                canzone_in_modifica = brano
                break

    return render_template(
        "index.html",
        utente=utente,
        canzoni=canzoni_filtrate,
        stats=stats,
        opzioni=opzioni,
        filtri=filtri,
        canzone_in_modifica=canzone_in_modifica,
    )

# Metodo Post per aggiungere, rimuovere e modificare le canzoni
@app.route("/aggiungi", methods=["POST"])
def aggiungi_canzone():
    utente = ottieni_utente_unico()
    titolo = request.form.get("titolo", "").strip()
    bpm_testo = request.form.get("bpm", "").strip()
    chiave = request.form.get("chiave", "").strip()
    genere = request.form.get("genere", "").strip()
    stato = request.form.get("stato", STATI_CANZONE[0]).strip()

    if stato not in STATI_CANZONE:
        stato = STATI_CANZONE[0]

    bpm = int(bpm_testo) if bpm_testo.isdigit() else 120

    if titolo and chiave and genere:
        conn = get_connessione()
        conn.execute(
            """
            INSERT INTO canzoni (user_id, titolo, bpm, chiave, genere, stato)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (utente.id, titolo, bpm, chiave, genere, stato),
        )
        conn.commit()
        conn.close()

    return redirect(url_for("index"))


@app.route("/modifica/<int:canzone_id>", methods=["POST"])
def modifica_canzone(canzone_id):
    utente = ottieni_utente_unico()
    titolo = request.form.get("titolo", "").strip()
    bpm_testo = request.form.get("bpm", "").strip()
    chiave = request.form.get("chiave", "").strip()
    genere = request.form.get("genere", "").strip()
    stato = request.form.get("stato", STATI_CANZONE[0]).strip()

    if stato not in STATI_CANZONE:
        stato = STATI_CANZONE[0]

    bpm = int(bpm_testo) if bpm_testo.isdigit() else 120

    if titolo and chiave and genere:
        conn = get_connessione()
        conn.execute(
            """
            UPDATE canzoni
            SET titolo = ?, bpm = ?, chiave = ?, genere = ?, stato = ?
            WHERE id = ? AND user_id = ?
            """,
            (titolo, bpm, chiave, genere, stato, canzone_id, utente.id),
        )
        conn.commit()
        conn.close()

    return redirect(url_for("index"))


@app.route("/elimina/<int:canzone_id>", methods=["POST"])
def elimina_canzone(canzone_id):
    utente = ottieni_utente_unico()
    conn = get_connessione()
    conn.execute(
        "DELETE FROM canzoni WHERE id = ? AND user_id = ?",
        (canzone_id, utente.id),
    )
    conn.commit()
    conn.close()

    return redirect(url_for("index"))

# Avvio del server in locale con porta personalizzata (28)
if __name__ == "__main__":
    PORTA_LOCALE = 28
    app.run(host="127.0.0.1", port=PORTA_LOCALE, debug=True)