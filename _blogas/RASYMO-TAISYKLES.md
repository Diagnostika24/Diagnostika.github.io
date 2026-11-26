# Diagnostika24 blogo rašymo taisyklės

Šį failą skaito ir žmogus, ir Claude (automatinė užduotis `blogo-eile`). Svetainėje nematomas.

## Kam rašome
Kauno ir Kauno rajono vairuotojams, kurių automobilis turi bėdą (lemputė, nesikuria, dingsta trauka). Jie ieško Google lietuviškai, dažnai telefone. Tikslas – kad straipsnis padėtų suprasti problemą ir paskatintų iškviesti mobilią diagnostiką.

## Tonas
- Rašo Ovidijus pirmu asmeniu („atvykstu“, „mačiau“, „mano praktikoje“), į skaitytoją – „jūs“.
- Paprastai, be žargono; terminą paaiškinti iškart (pvz. „avarinis režimas (limp mode)“).
- Sąžiningai: ne viską galima sutvarkyti vietoje – sakyti, kada reikia serviso.
- Lietuvių kalba be klaidų, lietuviškos kabutės „…“.

## Tikslumas (svarbiausia)
- Tik tai, kas tikrai žinoma. Jokių išgalvotų kainų (išskyrus svetainės: kompiuterinė diagnostika nuo 30 €, patikra prieš pirkimą 99 €), statistikos ar teisės aktų detalių.
- Atvejai – tik iš Diagnostika24 lentelės (Google Sheets „Ovidijaus finansai“, lapas „Diagnostika24“) arba svetainės atvejų puslapio. Automobilio markė/modelis/metai – taip; **jokių klientų vardų, telefonų, adresų, el. paštų, datų, kainų, kurias mokėjo klientas**, ir jokių vertinimų apie klientą.
- Jei atvejis neišspręstas – taip ir rašyti („rekomendavau servisą“), nieko negražinti.

## Struktūra (~700–1000 žodžių)
1. Įžanga 2–3 sakiniai: kas nutiko, ar tai pavojinga.
2. `##` skyriai: požymiai → dažniausios priežastys (iš praktikos) → ar galima važiuoti → ką daryti / kaip vyksta diagnostika → atvejai iš praktikos → `## Dažniausi klausimai` su 2–3 `###` klausimais.
3. Bent viena vidinė nuoroda: `/atvejai.html`, `/#skaiciuokle`, `/patikra-pries-pirkima.html` arba kitas blogo straipsnis `/blogas/<adresas>.html`.
4. Lentelė ar `>` patarimo blokas, kur tinka.
5. Pabaigoje CTA atsiranda automatiškai (šablone) – tekste nekartoti telefono.

## Failas
`_blogas/eile/YYYY-MM-DD-adresas.md`:
```
---
pavadinimas: Klausimo ar problemos formos pavadinimas (iki ~65 simb.)
aprasymas: Google aprašymas 120–155 simb., su raktažodžiu ir „Kaune“, jei tinka.
data: YYYY-MM-DD   (paskelbimo diena – antradienis)
adresas: lotyniskos-raides-be-diakritiku
tema: Lemputės skydelyje | Nesikuria | Variklis | Dyzelis | Elektronika | Patarimai
---
```
Po pakeitimų: `python _blogas/publikuoti.py`, tada commit ir push.

## Grafikas
Po vieną straipsnį kas antradienį. Eilėje turi būti bent 4 savaitės į priekį. Temos – `_blogas/temos.md`.
