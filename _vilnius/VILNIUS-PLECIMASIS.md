# Diagnostika24 Vilniuje: kas pakeista ir ką daryti po kėlimo

Repo yra viešas, todėl čia tik svetainės ir Google darbai. Skelbiu tekstai: `SKELBIU-VILNIUS.md`.

## 1. Kas pakeista

| Kur | Kas |
|---|---|
| `vilnius/index.html` | naujas puslapis `https://diagnostika24.lt/vilnius/` |
| `og-vilnius.jpg` | paveikslėlis, kuris matosi pasidalijus nuoroda |
| `index.html` | `areaServed` duomenyse pridėtas Vilnius ir Vilniaus rajonas; viena eilutė po aptarnavimo zona; nuoroda poraštėje |
| `patikra-pries-pirkima.html` | viena pastaba po kainomis; nuoroda poraštėje |
| `atvejai.html` | nuoroda poraštėje |
| `_blogas/meniu.html` | punktas „Vilnius“ visų puslapių meniu |
| `_blogas/sablonai/` | nuoroda poraštėje ir straipsnių pabaigoje |
| `_blogas/publikuoti.py` | `/vilnius/` įtrauktas į sitemap; Vilniaus puslapyje meniu veda į jo paties blokus |
| `.github/workflows/blogas.yml` | kasdienis darbas išsaugo ir Vilniaus puslapį |
| `leadai.js` | Vilniaus formos užklausos pažymimos „Vilnius“ |
| `llms.txt` | Vilniaus dalis |

Kauno puslapių pavadinimai, aprašymai, antraštės, tekstai, kainos ir adresai nepakeisti. `robots.txt` nekeistas: jis viską leidžia ir rodo sitemap.

### Kur įrašytos Vilniaus kainos

Keičiant kainą, pakeisti visur:

1. `vilnius/index.html`: skaičiuoklėje (`data-price` ir matomas tekstas), kainų kortelėse, patikros aprašyme ir duomenyse (`offers`).
2. `llms.txt`, skyrius „Vilnius“.
3. Bendro Skelbiu skelbimo tekstas (`SKELBIU-VILNIUS.md`).

## 2. Prieš kėlimą

- [x] Vilniaus kainos įrašytos: diagnostika 35 €, trumpa patikra 50 €, pilna 99 €, atvykimas 35 €/val. Kitos skaičiuoklės kainos išvestos iš Kauno kainų ir 35 €/val., suapvalintos iki 5 €.
- [ ] [Search Console](https://search.google.com/search-console): „Performance“ → laikotarpis 28 dienos → „Export“. Tą patį padaryti su 3 mėnesių laikotarpiu. Failus pasilikti: tai Kauno atskaitos taškas.
- [ ] GitHub → repo „Settings“ → „Pages“ → pažymėti „Enforce HTTPS“. Dabar `http://diagnostika24.lt` nenukreipia į `https`.

## 3. Kėlimo diena

- [ ] `https://diagnostika24.lt/vilnius/` atsidaro telefone ir kompiuteryje.
- [ ] „Skambinti“ telefone atidaro +370 648 86734.
- [ ] Bandomoji užklausa su žyma „TESTAS“ atėjo į el. paštą ir į „Leadai“ su puslapiu „Vilnius“.
- [ ] `https://diagnostika24.lt/sitemap.xml` yra `/vilnius/`.

### Duomenų testai

- [ ] [Rich Results Test](https://search.google.com/test/rich-results) su `https://diagnostika24.lt/`: turi rasti vietinę įmonę (Local business), be klaidų.
- [ ] Rich Results Test su `https://diagnostika24.lt/vilnius/`: turi rasti kelią (Breadcrumbs), be klaidų.
- [ ] [validator.schema.org](https://validator.schema.org/) su tais pačiais adresais: 0 klaidų. „Service“ matosi tik čia, Google testas tokio tipo nerodo.

### Search Console

Kai kurie mygtukai gali būti lietuviški, tvarka ta pati.

1. [ ] „Sitemaps“: ar prie `sitemap.xml` būsena „Pavyko“ (Success). Jei failo sąraše nėra: laukelyje „Pridėti naują svetainės schemą“ įrašyti `sitemap.xml` → „Pateikti“.
2. [ ] Viršuje esančiame paieškos lauke (URL inspection) įklijuoti `https://diagnostika24.lt/vilnius/`.
3. [ ] „Test live URL“: turi rodyti, kad puslapį galima indeksuoti.
4. [ ] „Request indexing“. Vieno karto užtenka, kartojimas nepagreitina.
5. [ ] Tą patį vieną kartą padaryti su `https://diagnostika24.lt/`, nes jame atsirado nuoroda į Vilnių.

Google rašo, kad indeksavimas trunka nuo kelių dienų iki kelių savaičių.

## 4. Google įmonės profilis

**Vienas profilis, antro nekurti.** Pagal Google taisykles įmonė, kuri važiuoja pas klientus, turi vieną profilį visai savo zonai. Atskiras profilis leidžiamas tik tada, kai kitoje vietoje yra atskira darbo vieta su savo darbuotojais. Už taisyklių pažeidimą Google gali sustabdyti ir esamą profilį.

Daryti, kai `/vilnius/` jau veikia internete:

1. [ ] Google paieškoje prisijungus įrašyti įmonės pavadinimą → „Redaguoti profilį“ → „Vietovė“.
2. [ ] Prie „Aptarnaujama sritis“ → „Redaguoti“.
3. [ ] Patikrinti, ar Kaunas ir Kauno rajonas sąraše yra. Jų nešalinti.
4. [ ] Pridėti „Vilnius“ ir „Vilniaus rajonas“ → „Išsaugoti“.
5. [ ] Tą pačią dieną nekeisti pavadinimo, kategorijos, telefono ir svetainės nuorodos.
6. [ ] Po 48 valandų patikrinti, ar pakeitimas matosi.
7. [ ] Paskelbti naujieną profilyje: „Diagnostika24 dabar ir Vilniuje“ su nuoroda į `https://diagnostika24.lt/vilnius/`.

Google leidžia iki 20 sričių, o visa zona turi tilpti į maždaug 2 valandų kelią nuo įmonės. Vilnius telpa.

Vilniaus žemėlapio rezultatuose aukštai būti nesitikėti: Google vertina atstumą iki įmonės, o ji yra Kaune.

## 5. Po kėlimo

| Kada | Ką patikrinti |
|---|---|
| Po 1 dienos | kasdienis blogo darbas GitHub „Actions“ baigėsi be klaidų |
| Po 3–7 dienų | URL inspection: `/vilnius/` indeksuotas, „Google-selected canonical“ rodo į jį patį, ne į pagrindinį puslapį |
| Po 2, 4 ir 8 savaičių | „Performance“: Kauno užklausos (filtras „kaun“) palyginti su 2 skyriaus eksportu; Vilniaus užklausos (filtras „viln“) |

Jei Kauno užklausų paspaudimai ir pozicijos pastebimai krenta dvi savaites iš eilės, pirmiausia nuimti Vilniaus nuorodas iš Kauno puslapių ir stebėti dar dvi savaites. Per šventes paieškų paprastai mažiau, todėl lyginti panašias savaites.

Google Analytics Vilniaus veiksmai atskirti: įvykiai `skambutis`, `sms` ir `skaiciuokle_uzsakymas` su `vieta = vilnius`.

## 6. Kaip atšaukti

`git revert` visiems Vilniaus pakeitimams ir `git push`. Tada iš Google profilio pašalinti Vilniaus sritis ir grąžinti ankstesnį Skelbiu tekstą.

## Šaltiniai

- [Aptarnaujama sritis (Google)](https://support.google.com/business/answer/9157481?hl=lt)
- [Įmonės profilio gairės (Google)](https://support.google.com/business/answer/3038177)
- [URL inspection (Google)](https://support.google.com/webmasters/answer/9012289)
- [Pakartotinis indeksavimas (Google)](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl)
- [„Doorway“ puslapių taisyklė (Google)](https://developers.google.com/search/docs/essentials/spam-policies)
