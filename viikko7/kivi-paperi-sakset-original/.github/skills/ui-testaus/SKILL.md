---
name: ui-testaus
description: 'Testaa Kivi-Paperi-Sakset-sovelluksen web-käyttöliittymän oikeassa selaimessa Playwright MCP:n avulla. Käytä aina, kun käyttöliittymää on muutettu tai käyttäjä pyytää tarkistamaan tai testaamaan web-käyttöliittymän toimivuuden.'
---

# Web-käyttöliittymän selaintestaus

Suorita käyttöliittymän testaus seuraavien vaiheiden mukaan:

1. **Varmista, että sovellus on käynnissä:** Tarkista, vastaako sovellus osoitteessa `http://127.0.0.1:5001`. Jos ei, käynnistä se projektin käynnistyskomennolla (esim. `uv run python src/app.py`) taustaprosessina ja varmista, että palvelin vastaa.
2. **Testaa selaimella Playwright MCP:n avulla:** Käytä Playwright MCP -työkaluja (älä pelkästään lue koodia tai aja pelkkiä yksikkötestejä).
3. **Käy läpi seuraavat testitilanteet:**
   - **Kaikki pelimoodit:** Kokeile ihminen vs. ihminen, helppo tekoäly ja parannettu tekoäly.
   - **Pelin päättyminen ja kahden voiton johto:** Pelaa peli loppuun ja varmista, että peli päättyy vasta, kun toisella on vähintään 3 voittoa ja vähintään 2 voiton johto (esim. 3–2 ei vielä lopeta peliä, mutta 4–2 lopettaa).
   - **Uusi peli:** Varmista, että uuden pelin aloittaminen nollaa pisteet ja mahdollisen kierroshistorian.
   - **Virheellinen syöte / reunatapaus:** Kokeile esimerkiksi päättyneen pelin jälkeistä toimintaa tai virheellistä syötettä/pyyntöä ja varmista, ettei sovellus kaadu.
4. **Raportoi tulokset:** Esitä lopuksi tiivis lista jokaisesta testatusta tilanteesta, sen lopputuloksesta (OK / Virhe) sekä mahdollisista havainnoista tai virheistä.
