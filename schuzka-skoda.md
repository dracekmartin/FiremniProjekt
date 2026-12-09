# Schůzka se Škodou: hostování miniaplikací a odevzdání

Termín domluví autor. Cíl: dohodnout se, jak v odevzdání vést změny od schválení specifikace, hlavně náhradu
hostování miniaplikací stránkou Domů kolegy. Podklady pod body jsou ověřené v repu EDISON2 (`main` k 9. 12. 2026,
`71da3159`) a v `plneni-specifikace.md`.

## Body k projednání

1. **Hostování miniaplikací nahradila stránka Domů kolegy.** Jak to vést v textu o odchylkách?
   Specifikace odchylky dovoluje, když se popíšou a zdůvodní (ř. 188). Malé změny jdou do průběžných zpráv,
   větší se se supervizorem probírají (ř. 479). Tahle je větší.
2. **Stačí doložit hostování zmrazenou verzí `8f7b18fd`?** Zdrojáky jsou v `odevzdani/EDISON2-8f7b18fd.zip`,
   commit je ve firemním repu. Jestli zmrazená verze poběží proti dnešnímu serveru, je neověřené.
3. **Hodnocení na dvou stavech.** Miniaplikace M1, M3, M10, M11 a S13 na `8f7b18fd`, zbytek na `main`?
   EDUPDATE2 je napsaný už ve `8f7b18fd`, zapnutý na stanicích a nový shell jako výchozí jsou jen v `main` (MS5, MS6).
4. **Jak uvést práci kolegů v `main`.** Filtr miniaplikací podle licence (M4) napsali Zeman a Kaška, autor ho
   přesunul do deskriptoru. Karty s filtrem napsali Kaška (Mzdy), Zeman a Mráz (Vozidla). Stačí sloupec „kdo“
   v přehledu plnění a dokument o autorství?
5. **Podoba dokumentu o autorství a exportu logu** (ř. 509-510). Stačí tabulka podílů po souborech
   z `git blame` a výpis autorových commitů, nebo chce jiný formát? Jaká hranice pro „autorův soubor“
   (dnes aspoň 95 % řádků)?
6. **Co odevzdat z legacy repa EDISON.** Hlavně most `EDISONMAIN2API` (76,5 % autora), dílčí úpravy
   v `EDLOADER` a `UPDATERCL`. Celé soubory, nebo jen výpis změn?
7. **Další odchylky.** Novinky po aktualizaci jdou z Nápovědy MLWebu místo souborů u vydání (U6),
   přehledy Mezd a Vozidel čtou nový serverový kontrakt (M7). Vadí to?
8. **Pilot u všech zákazníků místo jednoho.** Instalace verze zapíná nový shell všude, kde uzel chybí
   (`5aae8591`, `383b5046`, ve vydání od 10. 11.). Bere se to jako splněný MS6? Co má obsahovat záznam pilotu
   (N1, N6, N8, N9)?
9. **Podíl AI.** Jak ho doložit a kolik ho popsat v dokumentaci AI? Z gitu se zjistit nedá.
10. **Termín a podoba dema.** Dock ze `8f7b18fd`, dnešní stránka Domů, nebo obojí?

## Časová osa hostování

| Datum | Kdo | Co | Commit |
| --- | --- | --- | --- |
| do 4. 11. | autor | dock s miniaplikacemi (AvalonDock), okno výběru, plocha jako připnutá miniaplikace | do `8f7b18fd` |
| 2.-3. 11. | Zeman | větev `domu-stranka`, stránka Domů nahradí dock | `3dcff868` až `b755a803` |
| 4. 11. | Zeman | merge `domu-stranka` do `main` | `989c97ed` |
| 5.-6. 11. | Zeman | karta Statistika údržby, filtr období | `f567a332`, `85adb3aa`, `da0cef01` |
| 10.-11. 11. | Zeman, Kaška | filtr miniaplikací podle licence (M4) | `33ab8ac1`, `bebace3e` |
| 6. 11.-2. 12. | Kaška | karty Mezd s filtrem, výška karet, okno tabulky z karty | `15476f4e`, `3263c65e` a další |
| 16. 11. | Mráz | rozšíření Statistiky údržby, karty Vozidel s filtrem | `1b87a700`, `6aa6d1d4` |
| 9. 12. | autor | přístup a vzhled karty deklaruje provider v deskriptoru | `71da3159` |

Kdo o náhradě rozhodl a jestli o tom existuje záznam, z repa zjistit nejde. Doplní autor.

Po zmrazení přišlo do `main` 53 commitů, které mění kód miniaplikací (`Home`, `MiniApps`, `Desktop`, galerie,
knihovny miniaplikací): Zeman 21, autor 16, Kaška 13, Mráz 3. Dvanáct z nich je z větve `domu-stranka` s datem
3.-4. 11. V gitu má Kaška jméno `stanislav-kaska` a Mráz `mno333onm`.

## Co zůstalo a co zmizelo

Zmizelo (`git diff --diff-filter=D 8f7b18fd 989c97ed`, 1 809 řádků): hostování `AvalonDockHost`, `IMiniAppHost`,
`MiniAppPlacement`, záhlaví a barvy záložek docku, okno výběru miniaplikací, plocha jako miniaplikace a jejich testy.
Balík `Dirkster.AvalonDock` už není v žádném projektu.

Zůstalo a stránka Domů na tom stojí: rozhraní `IMiniAppProvider`, `MiniAppCatalog` a `MiniAppDescriptor` (ve `8f7b18fd`
v `EDControls/dotnet/MiniApps`, autor je 12. 11. přesunul do `EDISONMAIN2.MiniApps`), legacy přehledy
(`EDISONMAIN2.LegacyMiniApps`), MHD Dispečink, Automatická obnova a uložení rozložení per server, firmu a uživatele
(`HomeScope`, ve `8f7b18fd` `DockScope`).

Podíl autora na kódu miniaplikací (`git blame -w -M -C`, složky `EDISONMAIN2/dotnet/MiniApps`, `Home`, `Desktop`,
okna miniaplikací, `EDISONMAIN2.MiniApps` a `EDISONMAIN2.LegacyMiniApps`):

| Stav | Soubory | Řádky | Autor |
| --- | ---: | ---: | ---: |
| `8f7b18fd` | 50 | 2 622 | 100 % |
| `main` 9. 12. | 92 | 6 892 | 34,3 % |

Ve `8f7b18fd` ležela rozhraní mimo tyto složky (`EDControls/dotnet/MiniApps`, 99 % autora), s nimi vychází 99,9 %.
Celé repo bez TemplateDesigneru, ServiceGtfsRt, `.claude` a `docs/analyzy`: `8f7b18fd` 89,3 %, `main` 72,0 %
(`odevzdani/autorstvi/`).

## Dock proti stránce Domů

| Požadavek | Dock (`8f7b18fd`, autor) | Stránka Domů (`main`, hlavně Zeman) |
| --- | --- | --- |
| M1 hostování, uspořádání, velikost | panely AvalonDock: dokování, záložky, plovoucí okna, velikost děličem | mřížka karet: pořadí tažením, tvar z menu nebo tažením za roh, zvětšení karty, karta v samostatném okně |
| M3 výběr miniaplikací | okno výběru přidává, křížek panelu odebírá | galerie podle agend přidává, menu karty odebírá |
| M10 přepnutí firmy, poškozený layout | layout se uloží a obnoví, poškozený se zahodí | totéž, staré rozložení docku převede na karty |
| M11 layout per uživatel a firma | `local.json` s klíčem server, port, firma, login | totéž |
| S13 plocha se zástupci | plocha jako připnutá miniaplikace v docku | sekce Zástupci nahoře na stránce |

Specifikace na ř. 448 chce pro hostování „established WPF docking/layout library“. Stránka Domů je vlastní mřížka.

## Možné cesty

**A. Odchylka s doklady.** Odevzdá se `main`. Hostování se hodnotí na `8f7b18fd` (zdrojáky, commit, snímky),
náhrada se popíše v odchylkách.

- Přínos: hodnotí se kód, který běží u zákazníků. Rozhraní a přehledy autora v něm dál běží.
- Pracnost: dokumentace, asi 1-2 dny.
- Rizika: hostování v běžícím produktu není autorovo. Jestli zmrazená verze poběží proti dnešnímu serveru
  (strom s moduly EDISON Cloud, kontrola verze při startu), je neověřené.

**B. Dock jako druhý host v `main` za přepínačem.** Dock se vrátí jako druhé zobrazení nad dnešními kartami,
uživatel si ho zapne v nastavení.

- Přínos: hostování autora běží v produktu a s knihovnou pro dokování, jak chce ř. 448.
- Pracnost: 3-5 dní.
- Rizika: firma udržuje dvě rozhraní pro tytéž karty a každá nová funkce karty musí fungovat v obou.
  Vyžaduje souhlas firmy.

**C. Samostatná větev z `main`, která dock vrátí.** Pár označených commitů nad dnešním `main`, odevzdává se z ní.

- Přínos: hodnotitelný stav s dnešní serverovou částí, produkce se nemění.
- Pracnost: 2-5 dní.
- Rizika: větev se do `main` nesloučí a u zákazníků neběží. Pilot a aktualizace se k ní nevztahují.
  Text to musí výslovně říct.
