import os
import secrets

from flask import Flask, flash, redirect, render_template, request, session, url_for

from pelitehdas import luo_peli
from tuomari import Tuomari


app = Flask(__name__)
app.secret_key = secrets.token_hex(32)

PELIT = {}
SIIRROT = {"k": "Kivi", "p": "Paperi", "s": "Sakset"}
PELIMUODOT = {
    "a": "Ihminen vastaan ihminen",
    "b": "Ihminen vastaan tekoäly",
    "c": "Ihminen vastaan parannettu tekoäly",
}


def _pelin_avain():
    if "peliavain" not in session:
        session["peliavain"] = secrets.token_urlsafe(16)
    return session["peliavain"]


@app.get("/")
def etusivu():
    peli = PELIT.get(session.get("peliavain"))
    return render_template(
        "index.html",
        peli=peli,
        siirrot=SIIRROT,
        pelimuodot=PELIMUODOT,
    )


@app.post("/uusi-peli")
def uusi_peli():
    tyyppi = request.form.get("pelimuoto", "")
    peliluokka = luo_peli(tyyppi)
    if peliluokka is None:
        flash("Valitse jokin tarjolla olevista pelimuodoista.")
        return redirect(url_for("etusivu"))

    PELIT[_pelin_avain()] = {
        "pelimuoto": tyyppi,
        "peliluokka": peliluokka,
        "tuomari": Tuomari(),
        "viimeisin_kierros": None,
        "voittaja": None,
        "kierroshistoria": [],
    }
    return redirect(url_for("etusivu"))


@app.post("/siirto")
def siirto():
    peli = PELIT.get(session.get("peliavain"))
    if peli is None:
        flash("Aloita ensin uusi peli.")
        return redirect(url_for("etusivu"))
    if peli["voittaja"] is not None:
        flash("Ottelu on jo päättynyt. Aloita uusi peli.")
        return redirect(url_for("etusivu"))

    eka = request.form.get("eka", "")
    toka = request.form.get("toka", "")
    if eka not in SIIRROT or (
        peli["pelimuoto"] == "a" and toka not in SIIRROT
    ):
        flash("Valitse siirroksi kivi, paperi tai sakset.")
        return redirect(url_for("etusivu"))

    if peli["pelimuoto"] != "a":
        toka = peli["peliluokka"].anna_toinen_siirto(eka)

    tuomari = peli["tuomari"]
    ekan_pisteet = tuomari.ekan_pisteet
    tokan_pisteet = tuomari.tokan_pisteet
    tuomari.kirjaa_siirto(eka, toka)
    peli["viimeisin_kierros"] = {"eka": eka, "toka": toka}
    if tuomari.ekan_pisteet > ekan_pisteet:
        tulos = "Eka pelaaja voitti"
    elif tuomari.tokan_pisteet > tokan_pisteet:
        tulos = (
            "Toka pelaaja voitti" if peli["pelimuoto"] == "a" else "Tekoäly voitti"
        )
    else:
        tulos = "Tasapeli"

    peli["kierroshistoria"].append({
        "numero": len(peli["kierroshistoria"]) + 1,
        "eka": eka,
        "toka": toka,
        "tulos": tulos,
    })

    ekan = tuomari.ekan_pisteet
    tokan = tuomari.tokan_pisteet

    if max(ekan, tokan) >= 3 and abs(ekan - tokan) >= 2:
        if ekan > tokan:
            peli["voittaja"] = "Eka pelaaja"
        else:
            peli["voittaja"] = (
                "Toka pelaaja" if peli["pelimuoto"] == "a" else "Tekoäly"
            )
    return redirect(url_for("etusivu"))


if __name__ == "__main__":
    app.run(port=int(os.environ.get("PORT", "5001")))
