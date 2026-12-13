## Osasiko agentti käyttää oman palvelimesi työkaluja oikein?
Kyllä osasi. Testasin kysymällä agentilta kysymyksiä ja agentti osasi valita oikean työkalun ja parametrit. Logista myös näki että agentti toimi hyvin.

## Miten docstringit vaikuttivat agentin toimintaan?
Agentti ei näe palvelimen koodia, joten docstringeillä on iso vaikutus. Jos docstringeillä oli selkeä kuvaus syntaksista, niin kutsut onnistuivat paljon paremmin.

## Mitä riskejä liittyisi palvelimeen, joka voisi myös muuttaa dataa, tai joka hakisi dataa epäluotettavista lähteistä?
- **Datan muuttaminen:** Jos palvelin voi muokata tai poistaa dataa, agentin väärinkäsitys tai väärin arvattu parametri voi vahingossa tehdä vääriä asioita, esim. tärkeiden tietojen poistamisen tai virheellisten tietojen tallentamisen.
- **Epäluotettavat lähteet:** Jos palvelin hakee dataa ulkopuolisista tai epäluotettavista lähteistä (esimerkiksi verkkosivuilta, kommenteista tai sähköposteista), datan sekaan voi olla piilotettu haitallisia komentoja jotka sitten voivat aiheuttaa pahuuksia.
