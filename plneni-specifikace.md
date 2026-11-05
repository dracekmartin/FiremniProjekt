# Plnění specifikace

Stav požadavků z `project-specification.tex` v repu EDISON2. Poslední kontrola 4. 11. 2026,
čtením kódu, testy se při ní nespouštěly.

Stavy:

- **splněno**: v kódu je všechno, co požadavek říká.
- **částečně**: něco chybí, co přesně, je pod tabulkou.
- **chybí**: v kódu není.
- **ověří provoz**: z repa to rozhodnout nejde, rozhodne měření, pilot nebo ruční průchod.

Uložení na stanici po uživateli a firmě (`local.json` s klíčem server, firma, login) se počítá
jako uložení per uživatel a firma.

## Shell

| ID | Požadavek | Stav |
| --- | --- | --- |
| S1 | Přihlášení proti Caché, režim určí backend | splněno |
| S2 | Firma při přihlášení, přepnutí za běhu | splněno |
| S3 | Strom modulů podle licence a práv | splněno |
| S4 | Hledání ve stromu | splněno |
| S5 | Oblíbené moduly | splněno |
| S6 | Legacy agendy, neagendová okna a nové aplikace přes můstek | splněno |
| S7 | Oblíbené, layouty a poslední firma se obnoví | částečně |
| S8 | Životní cyklus session | částečně |
| S9 | Kontrola verze při startu a za běhu | částečně |
| S10 | Připojení z `EDISONini.xml` | splněno |
| S11 | Změna hesla, vynucená změna | splněno |
| S12 | Přepnutí uživatele za běhu | splněno |
| S13 | Plocha se zástupci | splněno |
| S14 | Spuštěné agendy, fokus místo druhé kopie | splněno |
| S15 | Tiché přihlášení pod Windows identitou | splněno |
| S16 | Zapamatované jméno a heslo | částečně |
| S17 | Stav session vždy vidět | částečně |
| S18 | Limit nečinnosti na serveru, override per uživatel | částečně |
| S19 | Výchozí modul po přihlášení | splněno |

Co chybí:

- **S7**: poslední firma se pamatuje per Windows uživatel a server (`LocalPrefs.LastIdfaByServer`), ne per uživatel EDISONu.
- **S8**: odpočet (serverový idle timeout i vynucené odhlášení), zánik session s hláškou, řádné ukončení
  a varování při zavření jsou. Chybí akce „zavřít všechna okna". Výpadek sítě, při kterém zámek
  nezanikl, zůstane pro uživatele tichý (`LogoutWatcher.Tick`).
- **S9**: start spustí povinný update. Při neshodě verze za běhu shell jen skončí, restart s updatem
  nenabídne (`ServerSessionEnd`).
- **S16**: checkbox „Zapamatovat heslo" je vidět vždy, server ho zakázat nemůže (`LoginViewModel.ShowRemember`).
- **S17**: konec licence je vidět jen 7 dní před koncem a po něm (`LicenceNotice`), ne trvale.
- **S18**: limit nečinnosti drží server jako v legacy. Override per uživatel jsem nenašel, ověřit na serveru.

## Mini-apps

Hodnoceno na zmrazené verzi (viz [Zmrazená verze miniaplikací](#zmrazená-verze-miniaplikací)).
V `origin/main` hostování miniaplikací od 4. 11. 2026 nahradila domovská stránka kolegy.

| ID | Požadavek | Stav |
| --- | --- | --- |
| M1 | Hostující plocha, uspořádání a velikost | splněno |
| M2 | Rozhraní, přes které se agenda přihlásí | částečně |
| M3 | Výběr per uživatel v okně nastavení | částečně |
| M4 | Nabídka jen pro licencovanou agendu a s právem | chybí |
| M5 | Demonstrační mini-app nad daty agendy | splněno (MHD Dispečink) |
| M6 | Trvalý panel novinek z portálu | splněno |
| M7 | Legacy přehledy jako mini-apps | splněno |
| M8 | Obnova podle intervalu | částečně |
| M9 | Funkční omezení uživatele | částečně |
| M10 | Přepnutí uživatele nebo firmy, poškozený layout | splněno |
| M11 | Layout per uživatel a firma | splněno |

Co chybí:

- **M2**: rozhraní `IMiniAppProvider` existuje, providery jsou ale napevno v `AppBootstrapper.MiniAppProviders`.
  Žádná agenda se zatím nepřihlašuje sama.
- **M3**: přidává se přes výběr mini-aplikací, odebírá křížkem panelu. Chybí jedno okno nastavení,
  kde jde obojí.
- **M4**: výběr nabízí celý katalog, filtr podle licence a práv není (`EDISONMAIN2/dotnet/MiniApps/`,
  `docs/analyzy/miniaplikace-parita.md` bod A1).
- **M8**: interval obnovy je. U legacy přehledů ale každý tik vynutí přepočet na serveru
  (`LegacyDashboardMiniAppViewModel.Refresh` načítá s `refresh: true`). Specifikace chce jen načíst
  data připravená serverovou úlohou.
- **M9**: přehledy funkční omezení respektují, filtruje server (integrační test `LegacyDashboardTests`).
  U MHD Dispečinku neověřeno.

## Licencování

| ID | Požadavek | Stav |
| --- | --- | --- |
| L1 | Shell respektuje licenci | splněno |
| L2 | Strom modulů v Caché místo XML | částečně |
| L3 | Přehled session a odhlášení při limitu | částečně |
| L4 | Správce bez platné licence naimportuje novou | splněno |

Co chybí:

- **L2**: strom se čte z Caché (`Tree.cls`) a jde s vydáním. Zdrojem pravdy ale zůstává legacy XML,
  `Tree.cls` se z něj generuje (`tools/GenerateTree`, úloha tree-sync). Vývojáři tedy dál udržují XML.
  Atributy `info`, `icon`, `iconFav` a výchozí nastavení oken záznam stromu nenese.
- **L3**: správce při limitu odhlásí uživatele a přihlásí se. Okno aktivity je ale legacy `USERS.exe`,
  ne okno nového shellu (`LicenceVerifier`).

## Aktualizace

| ID | Požadavek | Stav |
| --- | --- | --- |
| U1 | Povinný update po přihlášení, nové stažení i výměna | částečně |
| U2 | Kontrola verze za běhu, serverové změny projdou | splněno |
| U3 | Nové stahování ze serverové instalace | částečně |
| U4 | Legacy klienti se aktualizují beze změny | splněno |
| U5 | Upozornění na novější verzi | splněno |
| U6 | Co je nového po updatu a před agendou | splněno |
| U7 | HTTPS a bez stahování binárek při Caché patchi | částečně |
| U8 | Během updatu serveru se nelze přihlásit | částečně |
| U9 | Správce vynutí odhlášení s odpočtem | splněno |
| U10 | Pozastavená distribuce | splněno |
| U11 | Update serveru jen oprávněný, jen bez uživatelů | splněno |

Co chybí:

- **U1**: koordinace v shellu je hotová. Soubory ale dál vyměňuje legacy `EDUPDATE.exe`, EDUPDATE2
  není zapnutý (`Updater.ActiveKind`).
- **U3**: nové stahování v EDUPDATE2 existuje a je otestované, ale neběží (viz U1).
- **U7**: EDUPDATE2 HTTPS zdroj přijme (`UpdateEngine`, test `UpdateEngineHttpTests`), ale neběží.
  Caché patch: instalace na serveru dál generuje `EDISONCRC.bin` jen z instalovaných souborů,
  takže stanice stáhne všechno. Chybí změna instalačního kroku a test tohoto scénáře.
- **U8**: shell odmítne pokračovat až po založení session (`Updater.Check`, příznak pending).
  Server sám přihlášení během updatu neodmítá.

## Toolkit

| ID | Požadavek | Stav |
| --- | --- | --- |
| T1 | Základ view modelu | splněno |
| T2 | Společné controly | částečně |
| T3 | Světlé a tmavé téma | splněno |
| T4 | Typovaný přístup k backendu, jedna session | splněno |
| T5 | Preference per uživatel a firma | splněno |
| T6 | Průvodce, vzory testů, mocky, Caché runner | částečně |
| T7 | Export seznamu, tisk | chybí |
| T8 | Pozice oken, reset, neuložené změny | částečně |
| T9 | Hlášení chyb na portál | částečně |
| T10 | Telemetrie použití | splněno |
| T11 | Panel podpory | splněno |
| T12 | Upgrade zachová preference | splněno |
| T13 | Téma a písmo za běhu, sdílené mezi aplikacemi | splněno |

Co chybí:

- **T2**: všechno je, jen sloupec typu číselník se kreslí jako text (`EDControls/dotnet/EDList/CLAUDE.md`).
- **T6**: mocky (`EDTesting/dotnet/MLRestMocks.cs`) a Caché runner (`MLTestCase`, `TestRunner`) jsou.
  Chybí psaný průvodce pro vývojáře agend, dnes je rozptýlený v CLAUDE.md.
- **T7**: seznam neumí export a toolkit nemá tisk seznamu.
- **T8**: pozice a velikost per uživatel a firma jsou. Reset layoutů je příkaz shellu, ne toolkitu.
  Dotaz na neuložené změny se ptá jen u Zavřít, Storno a Esc ve footeru, ne u křížku a Alt+F4,
  a okno si ho musí zapnout samo (`EDViewModel.ConfirmOnCancel`).
- **T9**: automatické hlášení, popis od uživatele a snímek jen vlastních oken jsou. Chybí ruční
  odeslání hlášení bez chyby.

## Nefunkční požadavky

| ID | Požadavek | Stav |
| --- | --- | --- |
| N1 | Zpětná kompatibilita, zámky | částečně |
| N2 | Oba shelly vedle sebe | ověří provoz |
| N3 | Testovatelnost, 80 % typů | částečně |
| N4 | Rozšiřitelnost bez změny shellu | částečně |
| N5 | Konfigurace na serveru | částečně |
| N6 | Výkon proti legacy | ověří provoz |
| N7 | Sdílené termíny na jednom místě | částečně |
| N8 | Konzistentní témata | ověří provoz |
| N9 | Windows 10/11, kanál vydání | ověří provoz |
| N10 | Podpora AI asistentů | splněno |
| N11 | Šifrované údaje, spustitelný klient po chybě updatu | částečně |
| N12 | UI nezamrzne bez indikátoru | částečně |
| N13 | Chyba okna neshodí klienta, agendy nepřežijí shell | částečně |
| N14 | Ovládání klávesnicí | částečně |

Co chybí:

- **N1**: sdílená session a úklid zámků při logoutu jsou otestované (`SessionLockTest.cls`).
  Že zámek jednoho klienta respektuje druhý, ověří pilot.
- **N2**: kód souběh podporuje. Ověří ho vývojářské stanice.
- **N3**: .NET 224 z 282 typů, 79,4 %, bez interop struktur 81,5 %. EDControls samotné 76 %.
  Caché (jen EDISON2): shell 2 ze 2 tříd, EDControls 6 z 11 (bez testu `Field`, `Group`, `Item`,
  `Column`, `MockList`). Pre-push hook běží. Postup počítání: v `EDISONMAIN2`, `EDControls`, `EDUPDATE2`
  se vezmou deklarace `class`, `record`, `struct` ze souborů `.cs` mimo `.xaml.cs`, `obj` a `bin`,
  bez typů odvozených z Window a Control. Typ je testovaný, když se jeho jméno objeví v testovém
  projektu. Číslo je proto horní odhad.
- **N4**: TemplateDesigner se přidal bez změny shellu. Nová mini-app ale vyžaduje zápis do `AppBootstrapper` (viz M2).
- **N5**: strom, licence i limit nečinnosti jsou v Caché. Strom se ale mění v XML (viz L2).
  Ověření na testovací instalaci chybí.
- **N6**: měření startu a spuštění agendy proti legacy shellu zatím neproběhlo.
- **N7**: sdílené termíny jsou v `EDStrings.xaml`. Duplikáty jsou „Ano"/„Ne" v `EDListParsing`
  a hláška `PopupDisplayer.ConfirmClose`. Záložní texty v `EDViewModel` a `EDPopup` čtou `EDStrings`
  a literál použijí, jen když prostředek chybí.
- **N8**: chybí záznam průchodu všech oken v obou tématech.
- **N9**: `net10.0-windows` a vydání přes existující kanál jsou, rozhodne pilot.
- **N11**: hesla šifruje DPAPI. Rollback při selhání updatu má EDUPDATE2, ten ale neběží (viz U1).
  Chybí test přerušeného updatu na stanici.
- **N12**: overlay je. Přihlášení ale běží synchronně na UI vlákně dřív, než se indikátor ukáže
  (`LoginViewModel.Login`).
- **N13**: globální handler výjimek a Job Object (`KillOnExit`) jsou. `KillOnExit` nemá test
  a kill shellu s otevřenými agendami jsem neověřil.
- **N14**: login a strom jdou z klávesnice. Mezi dvěma menu hlavního okna se šipkami přejít nedá.

## Milníky

| Milník | Plán | Stav |
| --- | --- | --- |
| MS1 Testovací infrastruktura | 6/2026 | splněno |
| MS2 Základ toolkitu | 6-8/2026 | splněno |
| MS3 Prototyp shellu | 8-10/2026 | částečně (L2, L3) |
| MS4 Mini-apps | 10/2026 | částečně (M4) |
| MS5 Aktualizace | 11-12/2026 | rozpracováno (EDUPDATE2 není zapnutý) |
| MS6 Pilot | 1/2027 | neběží |

## Výstupy a hodnocení

| Výstup | Stav |
| --- | --- |
| Zdrojový kód (bez TemplateDesigneru) | splněno |
| Dokumentace pro vývojáře | částečně |
| Zdůvodněné odchylky od specifikace | chybí |
| Dokumentace AI | částečně |
| Uživatelská dokumentace nového shellu | chybí |
| Dokument o souborech s podílem jiných autorů | chybí |
| Export git logu autora | chybí |
| Demo na vývojové instalaci s testovací firmou | ověří provoz |
| Vývojářské stanice na novém shellu, pilot u zákazníka | ověří provoz |
| Zpětná vazba autora TemplateDesigneru | ověří provoz |

Co chybí:

- **Dokumentace pro vývojáře**: je rozptýlená v CLAUDE.md, `docs/mlrest.md` a `EDControls/docs/wire-formaty.md`.
  Chybí souvislý dokument s přehledem architektury, průvodcem toolkitem a nastavením vývoje.
- **Dokumentace AI**: CLAUDE.md, hooky a skilly existují. Chybí text pro čtenáře s vzory, pravidly a pozorováními.
- **Export git logu**: při filtrování brát všechny identity autora.

## Zmrazená verze miniaplikací

David Zeman 3. a 4. 11. 2026 nahradil dock s miniaplikacemi domovskou stránkou (větev `domu-stranka`,
v `main` od commitu `989c97ed`). Smazal hostování (`AvalonDockHost`), okno výběru miniaplikací a plochu.
Rozhraní (`IMiniAppProvider`, `MiniAppCatalog`), legacy přehledy a MHD Dispečink zůstaly.
Do odevzdání jde poslední verze, ve které je kód miniaplikací celý autorův:

- repo `https://github.com/mlinecz/EDISON2.git`
- commit `8f7b18fd482dd14bc895dbbfac71d5f510e0a9d8` (4. 11. 2026, `origin/main` těsně před sloučením
  `domu-stranka`, všech 95 commitů v kódu miniaplikací je autorových)
- zdrojáky k tomuto commitu: `odevzdani/EDISON2-8f7b18fd.zip`

Zip nezávisí na EDISON2. Sestavit se ale dá jen s legacy DLL v `C:\Edison` a spustit proti serveru,
jehož Caché třídy odpovídají (kolega po 4. 11. upravil `DesktopShortcuts.cls`).

### Návrat k verzi

Samostatný klon, EDISON2 ani jeho hlavní pracovní kopie se nemění:

```
git clone https://github.com/mlinecz/EDISON2.git c:\MLineRepos\EDISON2-odevzdani
cd c:\MLineRepos\EDISON2-odevzdani
git checkout -b odevzdani 8f7b18fd
```

Když commit z GitHubu zmizí (přepis historie `main`), stačí rozbalit zip a založit v něm nové repo.

### M4 jako patche

M4 se píše na `main` v EDISON2, protože chybí i v produkci. Do zmrazené verze se přenese patchi,
které leží v `odevzdani/m4/`:

1. V klonu z předchozího kroku: `git cherry-pick <commity M4 z main>`. Konflikty (okno výběru v `main`
   už není) se vyřeší tady.
2. Patche, které jdou na zmrazenou verzi:
   `git format-patch 8f7b18fd..odevzdani -o c:\MLineRepos\FiremniProjekt\odevzdani\m4`
3. Obnova kdykoli později: klon na `8f7b18fd` a `git am c:\MLineRepos\FiremniProjekt\odevzdani\m4\*.patch`.
