# Zadání: doplnit mezery specifikace v EDISON2

Repo `c:\MLineRepos\EDISON2`, větev `main` od `b11474e7`. Požadavky pocházejí ze specifikace firemního projektu
(`c:\MLineRepos\FiremniProjekt\project-specification.tex`, sekce Functional a Non-Functional requirements).
Stav po položkách je v `c:\MLineRepos\FiremniProjekt\plneni-specifikace.md`, ale ten soubor proudy nemění,
přepočítá se až po slití všeho.

Každá položka níže je chování, které má po slití fungovat. Místa v kódu jsou výchozí bod, ne úplný výčet.

## Shell

1. **S7 poslední firma podle uživatele.** Dnes se pamatuje podle serveru a uživatele Windows
   (`LocalPrefs.LastIdfaByServer`, `AppBootstrapper.PreferredIdfa`, zápis v `SessionOpener` po `Accepted`).
   Hotovo: po přihlášení shell zjistí poslední firmu přihlášeného uživatele EDISONu (klíč `server:port|login`
   v `local.json`) a když se liší od firmy zvolené před přihlášením, založí session rovnou v ní. Stejně jako
   cesta odmítnuté licence v `SessionOpener` (session vzniká ve zvolené firmě). Starý klíč bez loginu se čte
   jako fallback.
   Rozhodnutí: zařadit podle doporučení, uživatel si to může rozmyslet a položku zrušit.
2. **S8 výpadek spojení.** Výpadek sítě, při kterém zámek session nezanikl, je dnes pro uživatele tichý
   (`LogoutWatcher.Tick`). Hotovo: uživatel vidí, že shell se serverem nekomunikuje (segment stavového řádku
   nebo pruh), a vidí i obnovení spojení. Akce „Zavřít všechna okna“ už je hotová (`02704b9d`).
3. **S9 změna verze za běhu.** Dnes shell při neshodě verze za běhu jen skončí s hláškou (`ServerSessionEnd`).
   Hotovo: shell nabídne restart, po kterém proběhne povinný update stejnou cestou jako při startu. Odmítne
   pracovat jen tehdy, když update proběhnout nemůže.
4. **S16 zapamatování hesla podle serveru.** Checkbox „Zapamatovat heslo“ je vidět vždy
   (`LoginViewModel.ShowRemember`). Hotovo: server může zapamatování hesla zakázat. Shell pak checkbox skryje
   a uložené heslo pro ten server smaže. Nastavení je v Caché podle vzoru ostatních nastavení přihlášení
   (`^EDISON("System","Login",...)`), název navrhne proud. Server bez nastavení se chová jako dnes.

## Miniaplikace

5. **M2 a N4 agenda se přihlásí sama.** Providery se dnes registrují řádkem v `AppBootstrapper.MiniAppProviders`.
   Hotovo: nový provider (`IMiniAppProvider`) se do katalogu dostane bez změny shellu. Způsob navrhne proud
   (atribut assembly, nebo hledání providerů v načtených knihovnách). Past: exe je single-file bundle, knihovny
   miniaplikací jsou v bundlu (`SingleFilePublish.targets`), hledání souborů vedle exe je nenajde.
6. **M9 MHD Dispečink a funkční omezení.** Ověřit, jestli serverová třída Dispečinku uplatňuje funkční omezení
   uživatele. Když ne, doplnit, nebo zapsat jako zjištění pro repo EDISON.

## Licencování

7. **L2 chybějící atributy stromu.** Záznam stromu v `Tree.cls` nenese `info`, `icon`, `iconFav` a výchozí
   nastavení oken z legacy XML. Hotovo: generátor `tools/GenerateTree` je přenese, `GetTree` je vrací, parity
   test `TreeGeneratorTests` je hlídá. Pasti: `Fill*` se needituje ručně, deploy `Tree.cls` musí být atomický
   (`EDISONMAIN2/CLAUDE.md`, Strom modulů).
8. **L3 okno session.** Při plném limitu souběžných přihlášení dnes správce dostane legacy `USERS.exe`
   (`LicenceVerifier`). Hotovo: správce uvidí aktivní session v okně nového shellu, jednu odhlásí a přihlásí se.
   Caché API pro seznam a odhlášení najde proud v legacy `USERS` (repo EDISON jen čte).

## Toolkit

9. **T2 sloupec číselník.** Sloupec typu `CODEBOOK` se kreslí jako text (`ListColumnType.Codebook`,
   `EDControls/dotnet/EDList/CLAUDE.md`). Hotovo: EDList ukáže text položky číselníku a řadí podle něj. Kontrakt
   v `CACHE/EDList.inc` a `EDControls/docs/wire-formaty.md` se rozšíří aditivně (starší klient ukáže hodnotu).
10. **T7 export a tisk seznamu.** EDList export nemá. Karty přehledů otevírají legacy tiskovou tabulku
    (`DashboardTableWindow`, okno 4002 `TISK.exe`). Hotovo: EDList umí export (aspoň CSV, Excel podle
    náročnosti) a tisk tam, kde ho legacy seznam nabízí. EDControls používá i TemplateDesigner bez legacy hosta
    (`WindowNavigator.WpfOnly`), cesta přes `TISK.exe` proto nesmí být jediná.
11. **T8 neuložené změny a reset rozložení z toolkitu.** Dotaz na neuložené změny dnes padá jen na Zavřít, Storno
    a Esc ve footeru a okno si ho zapíná samo (`EDViewModel.ConfirmOnCancel`). Hotovo: dotaz se ukáže i u křížku
    a Alt+F4 a dává ho toolkit. Reset rozložení oken nabízí toolkit, ne jen příkaz shellu.
12. **T11 verze v panelu Podpora.** Panel verzi neukazuje, od `2ef06130` ji posílá jen jako parametr Nápovědy,
    Novinek a zpětné vazby. Hotovo: panel ukáže verzi aplikace a kontext okna (`SupportActions.BuildVersionInfo`).

## Nefunkční požadavky

13. **N3 pokrytí testy nad 80 %.** Dnes 79,1 % nevizuálních typů. Postup počítání: v `EDISONMAIN2`, `EDControls`
    a `EDUPDATE2` deklarace `class`, `record`, `struct` v `.cs` mimo `.xaml.cs`, `obj`, `bin`, bez typů odvozených
    z Window a Control. Typ je testovaný, když se jeho jméno objeví v testovém projektu. Hotovo: aspoň 81 %
    po slití ostatních proudů. Navíc testová třída pro `EDISONMAIN2/CACHE/ALVA/EDISONMAIN2/API/SdileniDat.cls`
    a testy EDControls pro `Field`, `Group`, `Item`, `Column` a `MockList`. Proud běží jako poslední.
14. **N11 přerušený update.** EDUPDATE2 při selhání výměny vrátí původní soubory, test přerušení updatu na stanici
    ale chybí. Hotovo: scénář přerušeného updatu (proces ukončený uprostřed výměny) s ověřením, že klient
    znovu nastartuje. Existující scénáře: `UpdateEngineEdgeTests`, `RealFileSystemTests`, Windows Sandbox.
15. **N12 přihlášení nezamrzne.** Přihlášení běží synchronně na UI vlákně dřív, než se ukáže indikátor
    (`LoginViewModel.Login`). Hotovo: UI během přihlášení nezamrzne a indikátor je vidět hned.
16. **N13 zabitý shell.** Že agendy nepřežijí zabitý shell, se ověřilo jen ručně. Hotovo: automatický test
    (E2E nebo okenní), který zabije shell s otevřenou agendou a ověří, že agenda skončila.
17. **N14 klávesnice mezi menu.** Ověřit, jestli šipkami jde přejít mezi dvěma menu hlavního okna (lišta
    `TopBarPanel`). Když ne, opravit.

## Mimo toto zadání

- M1, M3 (hostování miniaplikací): čeká na schůzku se supervizorem.
- M8 (obnova bez přepočtu na serveru): odloženo, závisí na serverové úloze v repu EDISON.
- S18, U7, U8 a vše další v repu EDISON: jiné repo.
- T9: formulář zpětné vazby v panelu Podpora stačí, nic se neimplementuje.
- Ověření provozem (N1, N2, N6, N8, N9, pilot) a dokumenty k odevzdání (dokumentace, odchylky, průvodce T6).
- `plneni-specifikace.md` ve FiremniProjekt: přepočítá se po slití.
