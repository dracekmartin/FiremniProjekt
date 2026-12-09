# Plnění specifikace

Stav požadavků z `project-specification.tex` v repu EDISON2 na `main` (`71da3159`, 9. 12. 2026). Kontrola čtením
kódu a gitu, testy se při ní nespouštěly. Miniaplikace mají navíc sloupec se zmrazenou verzí `8f7b18fd`
(viz [Hostování miniaplikací](#hostování-miniaplikací)).

Stavy:

- **splněno**: v kódu je všechno, co požadavek říká.
- **částečně**: něco chybí, co přesně, je pod tabulkou.
- **chybí**: v kódu není.
- **ověří provoz**: z repa to rozhodnout nejde, rozhodne měření, pilot nebo ruční průchod.
- **splněno v kódu**: kód je hotový a zapnutý, z repa ale nejde ověřit, že ho mají zákazníci.
- **odchylka**: požadavek je naplněný jinak, než říká specifikace. Patří do zdůvodněných odchylek.

Sloupec **Kdo** říká, kdo požadavek v `main` naplnil (podle `git log` a `git blame`). Ve `8f7b18fd` je složka
`EDISONMAIN2` z 92,4 % autorova a celé repo z 89,3 % (`odevzdani/autorstvi/edison2-8f7b18fd/`). Kolega je ve sloupci,
když má na požadavku podstatný podíl.

Uložení na stanici po uživateli a firmě (`local.json` s klíčem server, firma, login) se počítá
jako uložení per uživatel a firma.

## Shell

| ID | Požadavek | Stav | Kdo |
| --- | --- | --- | --- |
| S1 | Přihlášení proti Caché, režim určí backend | splněno | autor |
| S2 | Firma při přihlášení, přepnutí za běhu | splněno | autor |
| S3 | Strom modulů podle licence a práv | splněno | autor |
| S4 | Hledání ve stromu | splněno | autor (F3 Kaška) |
| S5 | Oblíbené moduly | splněno | autor, Zeman (oddělení od plochy) |
| S6 | Legacy agendy, neagendová okna a nové aplikace přes můstek | splněno | autor |
| S7 | Oblíbené, layouty a poslední firma se obnoví | částečně | autor |
| S8 | Životní cyklus session | částečně | autor, Zeman (obnova session) |
| S9 | Kontrola verze při startu a za běhu | částečně | autor |
| S10 | Připojení z `EDISONini.xml` | splněno | autor |
| S11 | Změna hesla, vynucená změna | splněno | autor |
| S12 | Přepnutí uživatele za běhu | splněno | autor |
| S13 | Plocha se zástupci | splněno (sekce Zástupci stránky Domů) | autor, Zeman (sekce Zástupci, import staré plochy), Kaška |
| S14 | Spuštěné agendy, fokus místo druhé kopie | splněno | autor |
| S15 | Tiché přihlášení pod Windows identitou | splněno | autor |
| S16 | Zapamatované jméno a heslo | částečně | autor |
| S17 | Stav session vždy vidět | splněno | autor |
| S18 | Limit nečinnosti na serveru, override per uživatel | částečně | - |
| S19 | Výchozí modul po přihlášení | splněno | autor |

Co chybí:

- **S7**: poslední firma se pamatuje per Windows uživatel a server (`LocalPrefs.LastIdfaByServer`), ne per uživatel EDISONu.
- **S8**: odpočet, zánik session s hláškou, obnova session po restartu serveru nebo změně IP (Zeman, 18. 11.)
  a dotaz při zavření jsou. Chybí samostatná akce „zavřít všechna okna“. Výpadek sítě, při kterém zámek
  nezanikl, zůstane pro uživatele tichý (`LogoutWatcher.Tick`).
- **S9**: start spustí povinný update. Při neshodě verze za běhu shell jen skončí s hláškou, restart s updatem
  nenabídne (`ServerSessionEnd`).
- **S16**: checkbox „Zapamatovat heslo“ je vidět vždy, server ho zakázat nemůže (`LoginViewModel.ShowRemember`).
- **S18**: limit nečinnosti čte server z jednoho globálního nastavení (`ALVA.SYSTEM.Main.ExitTimeout`, repo EDISON).
  Override per uživatel v kódu není.

## Mini-apps

| ID | Požadavek | `8f7b18fd` | `main` | Kdo v `main` |
| --- | --- | --- | --- | --- |
| M1 | Hostující plocha, uspořádání a velikost | splněno (dock) | splněno (stránka Domů) | Zeman, Kaška |
| M2 | Rozhraní, přes které se agenda přihlásí | částečně | částečně | autor |
| M3 | Výběr per uživatel v okně nastavení | částečně | částečně | Zeman |
| M4 | Nabídka jen pro licencovanou agendu a s právem | chybí | částečně | Zeman, Kaška, autor |
| M5 | Demonstrační mini-app nad daty agendy | splněno (MHD Dispečink) | splněno | autor |
| M6 | Trvalý panel novinek z portálu | splněno | splněno (pruh podpory, nejde odebrat) | autor, Zeman (umístění vpravo) |
| M7 | Legacy přehledy jako mini-apps | splněno | částečně | autor, Kaška, Mráz a Zeman (karty s filtrem) |
| M8 | Obnova podle intervalu | částečně | částečně | autor |
| M9 | Funkční omezení uživatele | částečně | částečně | autor (`fo=1`) |
| M10 | Přepnutí uživatele nebo firmy, poškozený layout | splněno | splněno | autor, Zeman |
| M11 | Layout per uživatel a firma | splněno | splněno | autor, Zeman |

Co chybí v `main`:

- **M1**: karty nemají volnou pozici, mřížka je skládá za sebou. Pořadí i velikost jdou změnit. Specifikace
  (ř. 448) počítá s knihovnou pro dock, stránka Domů je vlastní mřížka. Odchylka.
- **M2**: `IMiniAppProvider` je. Od 9. 12. nese deskriptor i přístup a vzhled karty, shell o konkrétních přehledech
  neví (`71da3159`). Providery se ale dál registrují v `AppBootstrapper.MiniAppProviders`, žádná agenda
  se nepřihlašuje sama.
- **M3**: přidává galerie, odebírá menu karty. Jedno okno pro obojí není.
- **M4**: legacy přehledy smí jen uživatel s licenčním prvkem balíku Miniaplikace (15), přehledy Mezd navíc
  jen s oknem Mezd nebo Zaměstnanců ve stromu. MHD Dispečink a Statistika údržby prvek 15 nepotřebují, jen okno
  své agendy ve stromu. Filtr napsali Zeman (`33ab8ac1`) a Kaška (`bebace3e`),
  autor ho přesunul do deskriptoru (`71da3159`). Ostatní legacy dashboardy kontrolují jen balík, ne licenci
  rodičovské agendy (parita se starým shellem).
- **M7**: ve `8f7b18fd` šly všechny legacy přehledy přes existující serverový kontrakt (předpočítaná dávka).
  V `main` čte 7 ze 13 (Mzdy 52001, 52003, 52004 od Kašky, Vozidla 52006, 52010, 52011, 52015 od Mráze) přímo
  třídu agendy novou metodou `GetPrehled` s filtrem v kartě (`15476f4e`, `6aa6d1d4`). Specifikace chce
  existující kontrakt. Odchylka.
- **M8**: každý tik obnovy legacy přehledu vynutí přepočet na serveru (`LegacyDashboardMiniAppViewModel.Refresh`
  s `refresh: true`), přehledy s filtrem počítají na serveru při každém načtení. Specifikace chce jen načíst data
  připravená serverovou úlohou.
- **M9**: legacy přehledy posílají `fo=1`, omezení platí vždy (`60f0c15c`). U MHD Dispečinku funkční omezení
  v serverové třídě není vidět, neověřeno.

## Licencování

| ID | Požadavek | Stav | Kdo |
| --- | --- | --- | --- |
| L1 | Shell respektuje licenci | splněno | autor |
| L2 | Strom modulů v Caché místo XML | částečně | autor (generátor), Zeman (úpravy stromu) |
| L3 | Přehled session a odhlášení při limitu | částečně | autor |
| L4 | Správce bez platné licence naimportuje novou | splněno | autor |

Co chybí:

- **L2**: strom se čte z Caché (`Tree.cls`) a jde s vydáním. Zdrojem pravdy ale zůstává legacy XML,
  `Tree.cls` se z něj generuje (`tools/GenerateTree`, úloha tree-sync). Atributy `info`, `icon`, `iconFav`
  a výchozí nastavení oken záznam stromu nenese.
- **L3**: správce při limitu odhlásí uživatele a přihlásí se. Okno aktivity je ale legacy `USERS.exe`
  (`LicenceVerifier`).

## Aktualizace

| ID | Požadavek | Stav | Kdo |
| --- | --- | --- | --- |
| U1 | Povinný update po přihlášení, nové stažení i výměna | splněno v kódu | autor, Zeman (selhaná instalace) |
| U2 | Kontrola verze za běhu, serverové změny projdou | splněno | autor |
| U3 | Nové stahování ze serverové instalace | splněno v kódu | autor |
| U4 | Legacy klienti se aktualizují beze změny | splněno | autor |
| U5 | Upozornění na novější verzi | splněno | autor |
| U6 | Co je nového po updatu a před agendou | odchylka | autor |
| U7 | HTTPS a bez stahování binárek při Caché patchi | částečně | autor |
| U8 | Během updatu serveru se nelze přihlásit | částečně | autor |
| U9 | Správce vynutí odhlášení s odpočtem | splněno | autor |
| U10 | Pozastavená distribuce | splněno | autor |
| U11 | Update serveru jen oprávněný, jen bez uživatelů | splněno | autor |

Co chybí:

- **U1, U3**: EDUPDATE2 je výchozí updater (`294b026c`, `22d50965`): shell ho volí podle `^EDISON("System","NewUpdater")`
  a instalace verze uzel nastaví. Při selhání předá aktualizaci legacy `EDUPDATE.exe`. Neověřeno, že je
  `EDUPDATE2.exe` v ostrém manifestu vydání.
- **U6**: novinky jdou z Nápovědy MLWebu (`86c0608c`), ne ze souborů `_DIFF.INF` u vydání. Odchylka.
- **U7**: HTTPS zdroj je v `UpdateEngine` s testy. Instalace na serveru dál generuje `EDISONCRC.bin` jen
  z instalovaných souborů. Chybí změna instalačního kroku a test scénáře Caché patch.
- **U8**: shell odmítne pokračovat až po založení session (`Updater.Check`, příznak pending).
  Server sám přihlášení během updatu neodmítá.

## Toolkit

| ID | Požadavek | Stav | Kdo |
| --- | --- | --- | --- |
| T1 | Základ view modelu | splněno | autor |
| T2 | Společné controly | částečně | autor, Miesbauer (EDList, EDInputForm, styly) |
| T3 | Světlé a tmavé téma | splněno | autor |
| T4 | Typovaný přístup k backendu, jedna session | splněno | autor |
| T5 | Preference per uživatel a firma | splněno | autor |
| T6 | Průvodce, vzory testů, mocky, Caché runner | částečně | autor |
| T7 | Export seznamu, tisk | částečně | Kaška (okno tabulky z karty) |
| T8 | Pozice oken, reset, neuložené změny | částečně | autor |
| T9 | Hlášení chyb na portál | částečně | autor |
| T10 | Telemetrie použití | splněno | autor, Zeman (telemetrie toků) |
| T11 | Panel podpory | částečně | autor, Zeman |
| T12 | Upgrade zachová preference | splněno | autor |
| T13 | Téma a písmo za běhu, sdílené mezi aplikacemi | splněno | autor |

Co chybí:

- **T2**: sloupec typu číselník se kreslí jako text (`ListColumnType.Codebook`).
- **T6**: mocky (`EDTesting/dotnet/MLRestMocks.cs`) a Caché runner (`MLTestCase`, `TestRunner`) jsou.
  Chybí psaný průvodce pro vývojáře agend, dnes je rozptýlený v CLAUDE.md.
- **T7**: karty přehledů otevřou svou tabulku v legacy okně tiskové tabulky (`3263c65e`, Kaška). `EDList`
  export nemá a toolkit nemá tisk seznamu.
- **T8**: pozice a velikost per uživatel a firma jsou. Reset layoutů je příkaz shellu, ne toolkitu.
  Dotaz na neuložené změny se ptá jen u Zavřít, Storno a Esc ve footeru, ne u křížku a Alt+F4,
  a okno si ho musí zapnout samo (`EDViewModel.ConfirmOnCancel`).
- **T9**: automatické hlášení, popis od uživatele a snímek jen vlastních oken jsou. Chybí ruční
  odeslání hlášení bez chyby.
- **T11**: panel má kanály podpory, verzi ale neukazuje. Od `2ef06130` (Zeman, 3. 11.) ji posílá jen jako
  parametr Nápovědy, Novinek a zpětné vazby.

## Nefunkční požadavky

| ID | Požadavek | Stav | Kdo |
| --- | --- | --- | --- |
| N1 | Zpětná kompatibilita, zámky | částečně | autor, Zeman |
| N2 | Oba shelly vedle sebe | ověří provoz | autor |
| N3 | Testovatelnost, 80 % typů | částečně | autor |
| N4 | Rozšiřitelnost bez změny shellu | částečně | autor |
| N5 | Konfigurace na serveru | částečně | autor |
| N6 | Výkon proti legacy | ověří provoz | - |
| N7 | Sdílené termíny na jednom místě | částečně | autor |
| N8 | Konzistentní témata | ověří provoz | autor |
| N9 | Windows 10/11, kanál vydání | ověří provoz | autor |
| N10 | Podpora AI asistentů | splněno | autor |
| N11 | Šifrované údaje, spustitelný klient po chybě updatu | částečně | autor |
| N12 | UI nezamrzne bez indikátoru | částečně | autor |
| N13 | Chyba okna neshodí klienta, agendy nepřežijí shell | splněno | autor |
| N14 | Ovládání klávesnicí | částečně | autor, Kaška (F3) |

Co chybí:

- **N1**: sdílená session a úklid zámků při logoutu jsou otestované (`SessionLockTest.cls`).
  Že zámek jednoho klienta respektuje druhý, ověří pilot.
- **N2**: kód souběh podporuje. Ověří ho vývojářské stanice.
- **N3**: 316 ze 400 typů, 79,0 %, s novými knihovnami (`EDISONMAIN2.MiniApps`, `LegacyMiniApps`, `EDUpdateContract`)
  355 ze 449, 79,1 %. EDControls samotné 73,3 %. Nezávislý přepočet dal 79,2 %, čísla platí asi na 1 bod.
  Caché: shell 8 produkčních a 11 testovacích tříd, `API/SdileniDat.cls` (Zeman) vlastní test nemá.
  EDControls 6 testovacích (bez testu `Field`, `Group`, `Item`, `Column`, `MockList`). Pre-push hook běží.
  Postup počítání: v `EDISONMAIN2`, `EDControls`, `EDUPDATE2` se vezmou deklarace `class`, `record`, `struct`
  ze souborů `.cs` mimo `.xaml.cs`, `obj` a `bin`, bez typů odvozených z Window a Control. Typ je testovaný,
  když se jeho jméno objeví v testovém projektu. Číslo je proto horní odhad.
- **N4**: TemplateDesigner se přidal bez změny shellu. Nová mini-app vyžaduje jeden řádek v `AppBootstrapper` (viz M2).
- **N5**: strom, licence i limit nečinnosti jsou v Caché. Strom se ale mění v XML (viz L2).
  Ověření na testovací instalaci chybí.
- **N6**: měření startu a spuštění agendy proti legacy shellu neproběhlo. Je jen telemetrie spuštění shellu.
- **N7**: sdílené termíny jsou v `EDStrings.xaml`. Duplikáty: „Ano“/„Ne“ v `EDListParsing`, hláška
  `PopupDisplayer.ConfirmClose` a tooltip „Zavřít“ natvrdo v `HomeView.xaml` a `EdisonMainWindow.xaml`.
- **N8**: chybí záznam průchodu všech oken v obou tématech.
- **N9**: `net10.0-windows`, vydání přes existující kanál a hranice EDLOADERu Windows 10 1607 jsou. Rozhodne pilot.
- **N11**: hesla šifruje DPAPI. EDUPDATE2 při selhání výměny vrátí původní soubory (testy `UpdateEngineEdgeTests`,
  `RealFileSystemTests`, scénáře ve Windows Sandbox). Chybí test přerušeného updatu na stanici.
- **N12**: přihlášení běží synchronně na UI vlákně dřív, než se indikátor ukáže (`LoginViewModel.Login`).
- **N13**: globální handler výjimek a Job Object (`KillOnExit`) jsou, test ověřuje, že agenda je v jobu
  se zabitím při zavření (`ca155d72`). Zabití shellu s otevřenými agendami autor ověřil ručně 31. 8. 2026,
  záznam v repu není.
- **N14**: login a strom jdou z klávesnice. Mezi dvěma menu hlavního okna se šipkami přejít nedá (neověřeno po 4. 11.).

## Milníky

| Milník | Plán | Stav |
| --- | --- | --- |
| MS1 Testovací infrastruktura | 6/2026 | splněno |
| MS2 Základ toolkitu | 6-8/2026 | částečně (T9) |
| MS3 Prototyp shellu | 8-10/2026 | částečně (L2, L3) |
| MS4 Mini-apps | 10/2026 | částečně (M2, M3, M4, M8, M9), hostování je stránka Domů kolegy |
| MS5 Aktualizace | 11-12/2026 | částečně: EDUPDATE2 zapnutý, zbývá U7, U8, S9 a ostrý manifest |
| MS6 Pilot | 1/2027 | ověří provoz: nový shell je od 10. 11. výchozí u všech zákazníků |

MS6: instalace verze zapíná nový shell všude, kde uzel chybí (`5aae8591`, `383b5046`), stanice posílají telemetrii.
Záznam pilotu s kritérii (N1, N6, N8, N9) zatím není.

## Výstupy a hodnocení

| Výstup | Stav |
| --- | --- |
| Zdrojový kód (bez TemplateDesigneru) | splněno |
| Dokumentace pro vývojáře | částečně |
| Zdůvodněné odchylky od specifikace | chybí |
| Dokumentace AI | částečně |
| Uživatelská dokumentace nového shellu | chybí |
| Dokument o souborech s podílem jiných autorů | částečně (podklady) |
| Export git logu autora | částečně (podklady) |
| Demo na vývojové instalaci s testovací firmou | ověří provoz |
| Vývojářské stanice na novém shellu, pilot u zákazníka | ověří provoz |
| Zpětná vazba autora TemplateDesigneru | ověří provoz |

Co chybí:

- **Dokumentace pro vývojáře**: je rozptýlená v CLAUDE.md, `docs/mlrest.md` a `EDControls/docs/wire-formaty.md`.
  Chybí souvislý dokument s přehledem architektury, průvodcem toolkitem a nastavením vývoje.
- **Odchylky**: zatím známé jsou hostování miniaplikací (M1, viz níže), přehledy s filtrem mimo existující
  kontrakt (M7), zdroj novinek (U6) a pilot u všech zákazníků místo jednoho (MS6).
- **Dokumentace AI**: CLAUDE.md, hooky a skilly existují. Chybí text pro čtenáře s vzory, pravidly a pozorováními.
- **Autorství a git log**: podklady generuje `tools/autorstvi.py` (v tomto repu) do `odevzdani/autorstvi/` (viz níže).
  Chybí výběr souborů k odevzdání a ručně psaný popis sdílených souborů.

## Autorství

`tools/autorstvi.py` v tomto repu spočítá podíl autora po souborech (`git blame -w -M -C`), vypíše export autorova logu bez
commitů úlohy tree-sync a manifest hashů pro ověření proti firemnímu repu. TemplateDesigner, ServiceGtfsRt,
`.claude` a `docs/analyzy` se nepočítají, `Tree.cls` je generovaný.

| Stav | Autor | Ostatní | Autorovy commity od 1. 6. |
| --- | ---: | --- | ---: |
| EDISON2 `8f7b18fd` | 89,3 % | Miesbauer, Zeman | 597 |
| EDISON2 `main` 9. 12. | 72,0 % | Zeman 18 805 ř., Miesbauer 6 229, Kaška 3 062, Krhánek 1 949, Mráz 567 | 750 |
| EDISON, 9 složek | 2,5 % | legacy kód | 80 |

Krhánkovy řádky jsou hlavně průvodce zabezpečením konekce (`66e4d8d4`, `d9015036`), který specifikace nemá,
a úprava zdrojů EDUPDATE2 (`37e4562b`).

Z legacy repa EDISON patří k projektu hlavně `EDISONMAIN2API` (76,5 % autora). V `EDLOADER` (16 %)
a `UPDATERCL` (8 %) jsou autorovy jen úpravy, `Licence`, `EDISONMAIN`, `EDLIBRARY`, `MLRest` a `USERS`
mají podíl autora pod 5 %.

## Hostování miniaplikací

David Zeman 3. 11. 2026 nahradil dock s miniaplikacemi domovskou stránkou (`b755a803`, větev `domu-stranka`,
v `main` od merge `989c97ed` 4. 11.). Smazal hostování (`AvalonDockHost`), okno výběru miniaplikací a plochu.
Rozhraní (`IMiniAppProvider`, `MiniAppCatalog`), legacy přehledy a MHD Dispečink zůstaly a stránka Domů na nich stojí.
Poslední verze, ve které je kód miniaplikací celý autorův:

- repo `https://github.com/mlinecz/EDISON2.git`
- commit `8f7b18fd482dd14bc895dbbfac71d5f510e0a9d8` (4. 11. 2026, `origin/main` těsně před sloučením
  `domu-stranka`, všech 95 commitů v kódu miniaplikací je autorových)
- zdrojáky k tomuto commitu: `odevzdani/EDISON2-8f7b18fd.zip`

Zip nezávisí na EDISON2. Sestavit se ale dá jen s legacy DLL v `C:\Edison` a spustit proti serveru,
jehož Caché třídy odpovídají (kolega po 4. 11. upravil `DesktopShortcuts.cls`).

Odevzdává se stav `main`, hostování se doloží zmrazenou verzí. Jak to vést jako odchylku, se rozhodne
na schůzce se supervizorem. Větev `projekt` v klonu `c:\MLineRepos\EDISON2-projekt` (remote `osobni`) je
zmrazená jako záloha, dál se do ní nepřenáší.
