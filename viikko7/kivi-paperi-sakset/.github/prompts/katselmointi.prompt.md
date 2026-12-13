---
description: Katselmoi koko projektin lähdekoodi ja testit ilman tiedostojen muokkaamista
---

Tee perusteellinen koodin katselmointi koko projektille.

## Työskentelytapa (noudata tarkasti)
1. Katselmointi kohdistuu **koko projektiin** — älä rajaa katselmointia git diffiin tai viimeisimpiin muutoksiin.
2. Muodosta aivan ensin täydellinen luettelo kaikista projektin lähdekoodi- ja testitiedostoista ja lue jokainen niistä läpi kokonaisuudessaan.
3. Tee katselmointi kokonaan itse äläkä delegoi työtä aliagenteille.
4. **Älä muokkaa yhtäkään tiedostoa** katselmoinnin aikana.

## Tarkasteltavat näkökulmat
Käsittele jokainen alla oleva näkökulma omassa osiossaan:

### 1. Suunnitteluperiaatteet (Ohtu osa 4)
- Arvioi koodin toisteisuus (DRY), modulaarisuus, koheesio ja mahdolliset turhat tai kireät riippuvuudet.
- Tarkista, hyödynnetäänkö alkuperäistä pelilogiikkaa siististi vai onko logiikkaa kopioitu web-kerrokseen.

### 2. Testien kattavuus ja laatu
- Arvioi yksikkö- ja Robot Framework -testien kattavuus, luettavuus, toistettavuus ja reunatapausten käsittely (esim. kahden voiton johto ja virheelliset syötteet).

### 3. Tietoturva
- Tarkista erityisesti: onko sovellus käynnistetty `debug=True`-asetuksella, onko koodissa kovakoodattuja salaisuuksia (kuten `secret_key`), validoidaanko käyttäjän syötteet palvelinpuolella ja onko HTML-pohjissa XSS- tai muita ilmeisiä riskejä.

## Raportin muoto
- Ilmoita jokaisesta löydöksestä tarkka **tiedostopolku**, **rivinumerot** sekä konkreettinen **korjausehdotus**.
- Jos jostain näkökulmasta ei löydy huomautettavaa, kerro se selkeästi perusteluineen.
- Listaa raportin lopussa otsikon **Läpikäydyt tiedostot** alla jokainen tiedosto, jonka luit katselmoinnin aikana.
