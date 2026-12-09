# Autorství: EDISON2 `71da3159`

Revize `71da3159b78e64f42cbdf54716e3b5b47138224b`, metoda `git blame -w -M -C`, počítají se neprázdné řádky souborů s příponou .cls, .cs, .csproj, .inc, .mac, .md, .props, .ps1, .psm1, .py, .sh, .targets, .vb, .vbproj, .xaml.
Rozsah: celé repo. Vynecháno: TemplateDesigner, TemplateDesigner.Tests, ServiceGtfsRt, .claude, docs/analyzy. Generované soubory: EDISONMAIN2/CACHE/ALVA/EDISONMAIN2/API/Tree.cls. Ignorované commity: žádné.
Autorův soubor má aspoň 95% řádků autora, cizí méně než 5%, generovaný je soubor generátoru nebo má víc než polovinu řádků od úlohy tree-sync.
Řádky se počítají za celou historii, export logu jen za období projektu. Blame nevidí kód přenesený z jiného repa: přepsaný kód se počítá tomu, kdo ho zapsal.
Manifest uvádí hash git blobu (ne SHA-1 souboru), ověřuje se proti `git ls-tree -r <revize>`.

- Soubory: 922 (autorův 530, sdílený 280, cizí 111, generovaný 1)
- Řádky: 115491, autor 83158 (72.0 %), generováno 1721 (1.5 %)
- Z autorových řádků vzniklo před 2026-06-01: 7375 (8.9 %)
- Ostatní: David Zeman 18805, Jan Miesbauer 6229, Stanislav Kaška 3062, Jiří Krhánek 1949, Miroslav Mráz 567
- Autorovy commity v exportu logu od 2026-06-01 (bez merge a bez tree-sync): 750
- Testy v autorových souborech: 1820

## Po složkách

| Složka | Soubory | Řádky | Autor | Generováno | Testy autora |
| --- | ---: | ---: | ---: | ---: | ---: |
| `EDISONMAIN2.Tests` | 173 | 29915 | 75.5 % | 0 | 950 |
| `EDISONMAIN2` | 225 | 24767 | 59.1 % | 1721 | 40 |
| `EDControls` | 192 | 20938 | 63.9 % | 0 | 45 |
| `EDControls.Tests` | 115 | 16730 | 77.7 % | 0 | 466 |
| `tools` | 40 | 6504 | 84.9 % | 0 | 0 |
| `EDUPDATE2.Tests` | 25 | 5150 | 99.1 % | 0 | 236 |
| `EDISON2.IntegrationTests` | 40 | 2819 | 70.3 % | 0 | 56 |
| `EDISONMAIN2.LegacyMiniApps` | 33 | 2382 | 36.6 % | 0 | 0 |
| `EDUPDATE2` | 11 | 1722 | 98.9 % | 0 | 0 |
| `EDTesting` | 26 | 1669 | 96.8 % | 0 | 22 |
| `EDISON2.E2ETests` | 12 | 875 | 92.1 % | 0 | 5 |
| `docs` | 2 | 799 | 98.6 % | 0 | 0 |
| `EDUpdateContract` | 7 | 480 | 100.0 % | 0 | 0 |
| `EDISONMAIN2.MiniApps` | 16 | 387 | 88.6 % | 0 | 0 |
| `.` | 3 | 340 | 97.9 % | 0 | 0 |
| `EDUPDATE2.TestStub` | 2 | 14 | 100.0 % | 0 | 0 |

## Sdílené soubory

| Soubor | Řádky | Autor | Ostatní |
| --- | ---: | ---: | --- |
| `EDControls/dotnet/EDControlStyles/EDControlStyles.xaml` | 1879 | 38.2 % | Jan Miesbauer 1099; David Zeman 42; Stanislav Kaška 21 |
| `EDControls/dotnet/EDIcons/EDIcons.xaml` | 517 | 6.4 % | David Zeman 468; Jan Miesbauer 8; Stanislav Kaška 8 |
| `EDISONMAIN2/dotnet/Home/HomeView.xaml` | 446 | 8.7 % | David Zeman 362; Stanislav Kaška 33; Jan Miesbauer 12 |
| `EDControls/dotnet/EDViewModel/EDUsageTelemetry.cs` | 456 | 23.5 % | David Zeman 349 |
| `EDISONMAIN2/dotnet/Windows/EdisonMainWindow/EdisonMainWindow.xaml` | 970 | 67.3 % | David Zeman 298; Stanislav Kaška 10; Jan Miesbauer 8; Jiří Krhánek 1 |
| `EDControls.Tests/EDUsageTelemetryHookTests.cs` | 397 | 23.2 % | David Zeman 305 |
| `EDControls/dotnet/EDInputForm/EDInputForm.xaml.cs` | 695 | 58.0 % | Jan Miesbauer 292 |
| `EDControls.Tests/EDUsageTelemetryTests.cs` | 597 | 51.4 % | David Zeman 290 |
| `EDISONMAIN2.Tests/LogoutWatcherTests.cs` | 396 | 28.5 % | David Zeman 283 |
| `EDISONMAIN2/dotnet/Desktop/DesktopView.xaml` | 333 | 15.9 % | David Zeman 272; Jan Miesbauer 7; Stanislav Kaška 1 |
| `EDISONMAIN2/dotnet/Startup/ServerSessionEnd.cs` | 323 | 13.3 % | David Zeman 280 |
| `EDControls.Tests/EDFilterTests.cs` | 558 | 55.2 % | David Zeman 196; Stanislav Kaška 50; Jan Miesbauer 4 |
| `EDControls/dotnet/EDList/EDList.xaml.cs` | 407 | 42.8 % | Jan Miesbauer 220; David Zeman 9; Stanislav Kaška 4 |
| `EDISONMAIN2.Tests/MiniAppManagerTests.cs` | 334 | 30.2 % | David Zeman 233 |
| `EDISONMAIN2/dotnet/Home/HomeView.xaml.cs` | 247 | 5.7 % | David Zeman 214; Stanislav Kaška 19 |
| `EDControls/dotnet/EDViewModel/EDUsageTelemetryHook.cs` | 277 | 17.0 % | David Zeman 230 |
| `EDISONMAIN2/dotnet/MiniApps/MiniAppManager.cs` | 255 | 17.3 % | David Zeman 208; Stanislav Kaška 3 |
| `EDISONMAIN2/CACHE/ALVA/EDISONMAIN2/Tests/DesktopTest.cls` | 256 | 18.0 % | David Zeman 210 |
| `EDControls/dotnet/EDTheme/EDTheme.xaml` | 351 | 40.7 % | David Zeman 127; Jan Miesbauer 81 |
| `EDISONMAIN2/dotnet/Windows/EdisonMainWindow/EdisonMainViewModel.cs` | 1261 | 84.2 % | David Zeman 184; Stanislav Kaška 10; Jiří Krhánek 4; Jan Miesbauer 1 |
| `EDISONMAIN2/dotnet/Desktop/DesktopView.xaml.cs` | 258 | 28.3 % | David Zeman 185 |
| `EDISONMAIN2.Tests/EdisonMainWindowTreeTabsTests.cs` | 228 | 27.6 % | David Zeman 164; Stanislav Kaška 1 |
| `EDISONMAIN2.Tests/MiniAppSessionControllerTests.cs` | 372 | 55.9 % | David Zeman 164 |
| `EDControls.Tests/LegacyModuleHostTests.cs` | 1177 | 86.2 % | David Zeman 85; Stanislav Kaška 78 |
| `EDISONMAIN2/dotnet/Startup/LogoutWatcher.cs` | 226 | 28.8 % | David Zeman 161 |
| `EDControls.Tests/UserPrefsTests.cs` | 231 | 31.2 % | Jan Miesbauer 159 |
| `EDISONMAIN2/dotnet/Home/CardGridPanel.cs` | 170 | 7.1 % | David Zeman 114; Stanislav Kaška 44 |
| `EDISONMAIN2/dotnet/Windows/MiniAppGalleryWindow/MiniAppGalleryWindow.xaml` | 188 | 17.0 % | David Zeman 156 |
| `EDControls.Tests/Conventions/MachineLocalStateGuardTests.cs` | 160 | 5.0 % | Jan Miesbauer 152 |
| `EDISONMAIN2.Tests/UpdaterTests.cs` | 1183 | 87.7 % | David Zeman 146 |
| `EDISONMAIN2/dotnet/Windows/MiniAppGalleryWindow/MiniAppGalleryViewModel.cs` | 160 | 8.8 % | David Zeman 145; Stanislav Kaška 1 |
| `EDControls/dotnet/EDComponentToolbar/EDComponentToolbar.xaml.cs` | 153 | 5.2 % | Jan Miesbauer 145 |
| `EDControls/dotnet/EDInputForm/Field.cs` | 285 | 49.1 % | Jan Miesbauer 145 |
| `EDControls/dotnet/EDInputForm/EDInputForm.xaml` | 587 | 75.8 % | Jan Miesbauer 135; David Zeman 7 |
| `EDISONMAIN2/dotnet/Windows/LoginWindow/LoginWindow.xaml` | 187 | 24.1 % | David Zeman 141; Jan Miesbauer 1 |
| `EDControls.Tests/SupportPanelTests.cs` | 425 | 68.5 % | David Zeman 134 |
| `EDControls/dotnet/EDList/EDListColumnFactory.cs` | 163 | 22.7 % | Jan Miesbauer 126 |
| `EDControls/dotnet/EDFilter/EDFilter.xaml.cs` | 235 | 48.5 % | Jan Miesbauer 89; Stanislav Kaška 19; David Zeman 13 |
| `EDControls.Tests/EDComponentToolbarTests.cs` | 200 | 42.5 % | Jan Miesbauer 100; David Zeman 15 |
| `EDControls/dotnet/EDSupportPanel/SupportActions.cs` | 187 | 39.6 % | David Zeman 113 |
| `EDControls/dotnet/EDTheme/EDThemeDark.xaml` | 182 | 39.0 % | David Zeman 80; Jan Miesbauer 31 |
| `EDISONMAIN2/dotnet/Startup/LegacyApi.cs` | 148 | 26.4 % | David Zeman 109 |
| `EDISONMAIN2.Tests/DesktopTileMenuWindowTests.cs` | 144 | 25.0 % | David Zeman 108 |
| `EDISONMAIN2.Tests/UdrzbaStatistikaMiniAppViewTests.cs` | 121 | 11.6 % | David Zeman 98; Miroslav Mráz 9 |
| `EDISONMAIN2.Tests/DesktopViewModelTests.cs` | 193 | 45.1 % | David Zeman 106 |
| `EDControls.Tests/ColumnLayoutTests.cs` | 119 | 11.8 % | Jan Miesbauer 105 |
| `EDControls.Tests/EDInputFormParsingTests.cs` | 960 | 89.2 % | Jan Miesbauer 104 |
| `EDISONMAIN2.Tests/ModuleShortcutsServiceTests.cs` | 662 | 84.3 % | David Zeman 104 |
| `EDISONMAIN2/dotnet/Desktop/DesktopViewModel.cs` | 134 | 24.6 % | David Zeman 101 |
| `EDISONMAIN2/dotnet/Home/HomeViewModel.cs` | 114 | 13.2 % | David Zeman 99 |
| `EDControls/dotnet/EDViewModel/EDPopup.xaml.cs` | 136 | 28.7 % | Stanislav Kaška 74; Jan Miesbauer 19; David Zeman 4 |
| `EDControls/dotnet/EDComponentToolbar/EDComponentToolbar.xaml` | 133 | 28.6 % | Jan Miesbauer 81; David Zeman 14 |
| `EDISONMAIN2.Tests/EdisonMainViewModelServerUpdateTests.cs` | 444 | 78.8 % | David Zeman 94 |
| `EDISONMAIN2/dotnet/Windows/EdisonMainWindow/EdisonMainWindow.xaml.cs` | 354 | 73.4 % | David Zeman 70; Stanislav Kaška 24 |
| `EDControls.Tests/FieldValidationTests.cs` | 167 | 44.9 % | Jan Miesbauer 92 |
| `EDISONMAIN2.Tests/SessionOpenerUpdateTests.cs` | 653 | 86.2 % | David Zeman 90 |
| `EDControls.Tests/EDListImageColumnTests.cs` | 99 | 11.1 % | Jan Miesbauer 88 |
| `EDControls.Tests/EDLogoTests.cs` | 101 | 12.9 % | David Zeman 88 |
| `EDControls/dotnet/EDViewModel/LegacyModuleHost.cs` | 628 | 86.0 % | David Zeman 53; Stanislav Kaška 35 |
| `EDControls/dotnet/EDList/EDListParsing.cs` | 176 | 51.7 % | Jan Miesbauer 85 |
| `EDISONMAIN2.Tests/EdisonMainViewModelTests.cs` | 1134 | 92.5 % | David Zeman 70; Stanislav Kaška 15 |
| `EDControls/docs/wire-formaty.md` | 225 | 62.7 % | Jan Miesbauer 84 |
| `EDISONMAIN2/dotnet/Startup/Updater.cs` | 636 | 86.8 % | David Zeman 80; Jiří Krhánek 4 |
| `EDISONMAIN2.Tests/NetworkZoneHintTests.cs` | 94 | 11.7 % | David Zeman 83 |
| `EDControls/dotnet/EDSupportPanel/SupportPanelWindow.xaml` | 156 | 48.1 % | David Zeman 78; Jan Miesbauer 3 |
| `EDISONMAIN2/dotnet/Modules/ModulePreferencesService.cs` | 403 | 79.9 % | David Zeman 81 |
| `EDISONMAIN2/dotnet/Startup/NetworkLaunch.cs` | 216 | 62.5 % | David Zeman 81 |
| `EDISONMAIN2/dotnet/Windows/EdisonMainWindow/MiniAppSessionController.cs` | 174 | 53.4 % | David Zeman 81 |
| `EDControls/dotnet/EDFilter/EDFilterFieldBase.cs` | 90 | 12.2 % | Stanislav Kaška 43; Jan Miesbauer 31; David Zeman 5 |
| `EDISONMAIN2.Tests/ObnovaRelaceRevizeTests.cs` | 85 | 7.1 % | David Zeman 79 |
| `EDISONMAIN2.Tests/FavoritesCoordinatorTests.cs` | 223 | 66.8 % | David Zeman 74 |
| `EDISONMAIN2.Tests/MiniAppAccessTests.cs` | 109 | 33.0 % | David Zeman 65; Stanislav Kaška 8 |
| `EDISONMAIN2.Tests/TileLookTests.cs` | 75 | 5.3 % | David Zeman 71 |
| `EDControls.Tests/EDListFilterTests.cs` | 79 | 11.4 % | Jan Miesbauer 70 |
| `EDISONMAIN2.Tests/ShellSplitLimitsTests.cs` | 331 | 79.2 % | David Zeman 69 |
| `EDISONMAIN2/dotnet/Desktop/ModuleShortcutsService.cs` | 290 | 77.9 % | David Zeman 64 |
| `EDControls/dotnet/EDList/ColumnLayout.cs` | 71 | 11.3 % | Jan Miesbauer 63 |
| `EDISONMAIN2.Tests/SessionDataLoaderTests.cs` | 224 | 71.9 % | David Zeman 63 |
| `EDISONMAIN2.LegacyMiniApps/dotnet/FilteredDashboardMiniAppView.xaml` | 67 | 7.5 % | Stanislav Kaška 62 |
| `EDControls/CACHE/ALVA/EDControls/EDList/List.cls` | 82 | 25.6 % | Jan Miesbauer 61 |
| `EDISONMAIN2/dotnet/Desktop/DesktopShortcut.cs` | 164 | 62.8 % | David Zeman 61 |
| `EDISONMAIN2/dotnet/Windows/EdisonMainWindow/Modules/ModuleTreeState.cs` | 539 | 88.7 % | Stanislav Kaška 51; David Zeman 10 |
| `EDISONMAIN2.LegacyMiniApps/dotnet/LegacyDashboardMiniAppViewModel.cs` | 123 | 51.2 % | Stanislav Kaška 44; David Zeman 15; Miroslav Mráz 1 |
| `EDISONMAIN2.Tests/DesktopCoordinatorTests.cs` | 407 | 85.3 % | David Zeman 60 |
| `EDISONMAIN2/CLAUDE.md` | 134 | 55.2 % | David Zeman 60 |
| `EDISONMAIN2/dotnet/Windows/EdisonMainWindow/Modules/FavoritesCoordinator.cs` | 186 | 67.7 % | David Zeman 60 |
| `EDISONMAIN2.Tests/ModuleTreeStateSearchTests.cs` | 224 | 74.6 % | Stanislav Kaška 57 |
| `EDISON2.IntegrationTests/SessionIpMoveTests.cs` | 86 | 34.9 % | David Zeman 56 |
| `EDISONMAIN2/CACHE/ALVA/EDISONMAIN2/Tests/TelemetryContractTest.cls` | 125 | 55.2 % | David Zeman 56 |
| `EDControls/CACHE/ALVA/EDControls/EDList/MockList.cls` | 71 | 22.5 % | Jan Miesbauer 55 |
| `EDControls.Tests/LegacyExitCodesTests.cs` | 111 | 51.4 % | Stanislav Kaška 52; David Zeman 2 |
| `EDControls/CACHE/ALVA/EDControls/EDInputForm/Form.cls` | 242 | 78.1 % | Jan Miesbauer 53 |
| `EDControls/dotnet/MLRestAdapter.cs` | 152 | 65.1 % | David Zeman 53 |
| `EDControls/dotnet/UserPrefs/CacheUserPrefsService.cs` | 118 | 55.1 % | Jan Miesbauer 53 |
| `EDISONMAIN2/docs/zastupci-na-plose.md` | 162 | 67.3 % | David Zeman 47; Stanislav Kaška 6 |
| `EDControls.Tests/MLRestAdapterWithTests.cs` | 243 | 78.6 % | David Zeman 52 |
| `EDControls/CACHE/ALVA/EDControls/UserData.cls` | 69 | 24.6 % | Jan Miesbauer 52 |
| `EDControls/dotnet/EDInputForm/PlaceholderPicker.cs` | 62 | 16.1 % | Jan Miesbauer 52 |
| `EDISONMAIN2.LegacyMiniApps/CLAUDE.md` | 64 | 18.8 % | David Zeman 21; Stanislav Kaška 18; Miroslav Mráz 13 |
| `EDISONMAIN2/dotnet/Home/CardStatusLine.xaml` | 57 | 8.8 % | Stanislav Kaška 42; David Zeman 10 |
| `EDISONMAIN2/dotnet/Startup/AppBootstrapper.cs` | 499 | 89.6 % | David Zeman 52 |
| `EDISONMAIN2/dotnet/Windows/EdisonMainWindow/Modules/DesktopCoordinator.cs` | 162 | 67.9 % | David Zeman 52 |
| `EDISONMAIN2.Tests/EdisonMainViewModelDialogTests.cs` | 259 | 80.3 % | David Zeman 48; Stanislav Kaška 2; Jiří Krhánek 1 |
| `EDISONMAIN2/dotnet/Startup/NetworkZoneHint.cs` | 54 | 7.4 % | David Zeman 50 |
| `EDTesting/CACHE/ALVA/EDTesting/TestRunner.cls` | 291 | 82.8 % | Jan Miesbauer 50 |
| `EDControls/dotnet/ErrorReporting/LegacyExitCodes.cs` | 113 | 56.6 % | Stanislav Kaška 35; David Zeman 14 |
| `EDControls/dotnet/EDFilter/EDFilterCombo.xaml.cs` | 116 | 58.6 % | Jan Miesbauer 47; Stanislav Kaška 1 |
| `tools/GenerateTree/TreeGenerator.cs` | 464 | 89.7 % | David Zeman 48 |
| `EDISONMAIN2/dotnet/MiniApps/CLAUDE.md` | 61 | 23.0 % | David Zeman 39; Stanislav Kaška 8 |
| `EDISONMAIN2/dotnet/Windows/LoginWindow/LoginWindow.xaml.cs` | 110 | 58.2 % | David Zeman 46 |
| `EDISONMAIN2.Tests/LegacyDashboardMiniAppProviderTests.cs` | 103 | 56.3 % | Miroslav Mráz 25; Stanislav Kaška 20 |
| `EDControls/dotnet/EDViewModel/AsyncRelayCommand.cs` | 61 | 27.9 % | Jan Miesbauer 44 |
| `EDISONMAIN2/dotnet/Windows/EdisonMainWindow/ShellSplitLimits.cs` | 84 | 47.6 % | David Zeman 44 |
| `EDControls.Tests/ErrorReportsTests.cs` | 553 | 92.2 % | David Zeman 29; Stanislav Kaška 14 |
| `EDISONMAIN2/dotnet/Windows/EdisonMainWindow/TopBarPanel.cs` | 49 | 14.3 % | David Zeman 42 |
| `EDControls.Tests/EDThemePrimaryButtonTests.cs` | 55 | 25.5 % | David Zeman 41 |
| `EDISONMAIN2.Tests/ShellGlyphsTests.cs` | 59 | 30.5 % | David Zeman 41 |
| `EDControls.Tests/EDListRowTests.cs` | 52 | 23.1 % | Jan Miesbauer 40 |
| `EDControls/dotnet/EDViewModel/EDViewModel.cs` | 273 | 85.3 % | David Zeman 24; Jan Miesbauer 16 |
| `EDISON2.E2ETests/ShellSessionEndTests.cs` | 69 | 42.0 % | David Zeman 40 |
| `EDISONMAIN2.Tests/ServerSessionEndTests.cs` | 141 | 71.6 % | David Zeman 40 |
| `EDISONMAIN2/dotnet/WebHost/ShellWebView.cs` | 115 | 65.2 % | David Zeman 40 |
| `EDISONMAIN2.Tests/EdisonMainViewModelShellTests.cs` | 227 | 82.8 % | Stanislav Kaška 34; David Zeman 5 |
| `EDControls.Tests/EDThemeDataGridRowColorTests.cs` | 192 | 80.2 % | Stanislav Kaška 36; Jan Miesbauer 2 |
| `EDControls/CACHE/ALVA/EDControls/Tests/DesktopShortcutsTest.cls` | 269 | 85.9 % | David Zeman 38 |
| `EDISONMAIN2.Tests/NetworkLaunchTests.cs` | 180 | 78.9 % | David Zeman 38 |
| `EDISON2.IntegrationTests/UserPrefsTests.cs` | 246 | 85.0 % | David Zeman 37 |
| `EDISONMAIN2.Tests/EdisonMainViewModelStartTests.cs` | 218 | 83.0 % | David Zeman 36; Jiří Krhánek 1 |
| `EDISONMAIN2/dotnet/Home/MiniAppWindow.xaml` | 45 | 17.8 % | David Zeman 30; Stanislav Kaška 7 |
| `EDControls/dotnet/EDInputForm/ColorPreviewHexToBrushConverter.cs` | 42 | 14.3 % | Jan Miesbauer 36 |
| `EDISONMAIN2.Tests/EdisonMainWindowTopBarTests.cs` | 38 | 5.3 % | Stanislav Kaška 36 |
| `EDISONMAIN2.Tests/EdisonMainWindowTreeSearchTests.cs` | 133 | 72.9 % | Stanislav Kaška 35; David Zeman 1 |
| `EDControls.Tests/EDListSetDataTests.cs` | 309 | 88.7 % | Jan Miesbauer 35 |
| `EDISONMAIN2.Tests/EdisonMainViewModelMiniAppSwitchTests.cs` | 246 | 85.8 % | David Zeman 35 |
| `EDControls.Tests/Conventions/PreskoceniTestuCacheTests.cs` | 45 | 24.4 % | Jan Miesbauer 34 |
| `EDISONMAIN2/CACHE/ALVA/EDISONMAIN2/Tests/TreeTest.cls` | 316 | 89.2 % | David Zeman 34 |
| `EDControls/dotnet/EDList/EDListRow.cs` | 46 | 28.3 % | Jan Miesbauer 33 |
| `EDControls/dotnet/EDInputForm/Base64ToImageSourceConverter.cs` | 33 | 6.1 % | Jan Miesbauer 31 |
| `EDControls/dotnet/EDList/EDList.xaml` | 35 | 11.4 % | Jan Miesbauer 26; David Zeman 5 |
| `EDControls/dotnet/EDViewModel/EDPopup.xaml` | 52 | 40.4 % | David Zeman 21; Jan Miesbauer 10 |
| `EDISONMAIN2.Tests/ModuleLaunchabilityCheckTests.cs` | 163 | 81.0 % | Jan Miesbauer 22; David Zeman 9 |
| `EDISONMAIN2/dotnet/Windows/EDListTestWindow/EDListTestWindow.xaml.cs` | 38 | 18.4 % | Jan Miesbauer 31 |
| `EDControls/CACHE/ALVA/EDControls/DesktopShortcuts.cls` | 189 | 84.1 % | David Zeman 30 |
| `EDControls.Tests/BulkObservableCollectionTests.cs` | 63 | 54.0 % | Jan Miesbauer 29 |
| `EDControls.Tests/EDFooterTests.cs` | 301 | 90.4 % | Jan Miesbauer 29 |
| `EDISONMAIN2.Tests/TreeGeneratorTests.cs` | 262 | 88.9 % | David Zeman 29 |
| `EDControls.Tests/MlineLogoResourceTests.cs` | 154 | 81.8 % | David Zeman 28 |
| `EDControls/dotnet/EDFilter/EDFilter.xaml` | 49 | 42.9 % | Stanislav Kaška 13; Jan Miesbauer 11; David Zeman 4 |
| `EDControls/dotnet/EDFilterComboBox/EDFilterComboBox.cs` | 361 | 92.2 % | Jan Miesbauer 28 |
| `EDISONMAIN2.Tests/LegacyApiTests.cs` | 67 | 58.2 % | David Zeman 28 |
| `EDControls.Tests/ProcessWindowsTests.cs` | 119 | 77.3 % | David Zeman 27 |
| `EDControls/dotnet/EDViewModel/EDAction.cs` | 64 | 57.8 % | Jan Miesbauer 22; David Zeman 5 |
| `EDControls/dotnet/RestCallRunner.cs` | 160 | 83.1 % | David Zeman 27 |
| `EDISONMAIN2.Tests/LegacyDashboardMiniAppViewModelTests.cs` | 137 | 80.3 % | Stanislav Kaška 27 |
| `EDControls/dotnet/EDViewModel/IPopupDisplayer.cs` | 45 | 42.2 % | Jan Miesbauer 11; David Zeman 9; Stanislav Kaška 6 |
| `EDISONMAIN2.Tests/ModuleTreeStateFilterTests.cs` | 334 | 92.2 % | David Zeman 26 |
| `EDControls/CLAUDE.md` | 121 | 79.3 % | David Zeman 23; Jan Miesbauer 2 |
| `EDControls/dotnet/EDInputForm/EDInputFormWire.cs` | 143 | 82.5 % | Jan Miesbauer 25 |
| `EDISONMAIN2/dotnet/Windows/EdisonMainWindow/DataSharingRegistration.cs` | 27 | 7.4 % | David Zeman 25 |
| `EDControls/dotnet/EDSupportPanel/CLAUDE.md` | 67 | 64.2 % | David Zeman 24 |
| `EDISONMAIN2/dotnet/Modules/ExecutableModule.cs` | 160 | 85.0 % | David Zeman 24 |
| `EDISONMAIN2/dotnet/Startup/CLAUDE.md` | 83 | 71.1 % | David Zeman 24 |
| `EDISONMAIN2/dotnet/Windows/EDListTestWindow/EDListTestWindow.xaml` | 29 | 17.2 % | Jan Miesbauer 24 |
| `EDISONMAIN2.LegacyMiniApps/dotnet/LegacyDashboardMiniAppProvider.cs` | 64 | 64.1 % | Stanislav Kaška 14; Miroslav Mráz 8; David Zeman 1 |
| `EDUPDATE2.Tests/UpdateScenarioTests.cs` | 448 | 94.9 % | Jiří Krhánek 23 |
| `EDControls.Tests/EDInputFormViewTests.cs` | 345 | 93.6 % | Jan Miesbauer 13; David Zeman 9 |
| `EDControls.Tests/EdisonLaunchArgsTests.cs` | 271 | 91.9 % | David Zeman 22 |
| `EDControls/dotnet/EDList/BulkObservableCollection.cs` | 26 | 15.4 % | Jan Miesbauer 22 |
| `EDControls/dotnet/EDList/ListColumn.cs` | 24 | 8.3 % | Jan Miesbauer 22 |
| `EDControls/dotnet/EDLogo/EDLogo.xaml` | 24 | 8.3 % | David Zeman 22 |
| `EDISONMAIN2.Tests/LegacyDashboardMiniAppViewTests.cs` | 188 | 88.3 % | Stanislav Kaška 22 |
| `EDISONMAIN2.Tests/MiniAppTestDoubles.cs` | 51 | 56.9 % | David Zeman 22 |
| `EDISONMAIN2.Tests/TileGridPanelLayoutTests.cs` | 74 | 70.3 % | David Zeman 22 |
| `EDUPDATE2.Tests/UpdateEngineHttpTests.cs` | 418 | 94.7 % | Jiří Krhánek 22 |
| `EDControls/CACHE/ALVA/EDControls/EDList/Column.cls` | 25 | 16.0 % | Jan Miesbauer 21 |
| `EDControls/dotnet/EDInputForm/EDInputFormController.cs` | 108 | 80.6 % | Jan Miesbauer 21 |
| `EDISON2.IntegrationTests/LogoutWatcherTests.cs` | 74 | 71.6 % | David Zeman 21 |
| `EDISONMAIN2.Tests/ManualUpdateTests.cs` | 355 | 94.1 % | David Zeman 21 |
| `EDControls/dotnet/EDInputForm/FieldType.cs` | 76 | 73.7 % | Jan Miesbauer 20 |
| `EDControls/dotnet/EDStrings/EDStrings.xaml` | 37 | 45.9 % | David Zeman 16; Jan Miesbauer 4 |
| `EDControls/dotnet/EDViewModel/AccessTable.cs` | 42 | 52.4 % | David Zeman 20 |
| `EDControls/dotnet/EDViewModel/CLAUDE.md` | 63 | 68.3 % | David Zeman 15; Jan Miesbauer 5 |
| `EDISONMAIN2.Tests/EdisonMainWindowLayoutTests.cs` | 53 | 62.3 % | David Zeman 20 |
| `EDISONMAIN2/dotnet/Desktop/CLAUDE.md` | 26 | 23.1 % | David Zeman 20 |
| `EDControls/dotnet/ErrorReporting/ErrorReportingPipeline.cs` | 293 | 93.5 % | Stanislav Kaška 11; David Zeman 8 |
| `EDControls/dotnet/UserPrefs/IUserPrefsService.cs` | 30 | 36.7 % | Jan Miesbauer 19 |
| `EDISONMAIN2.LegacyMiniApps/dotnet/LegacyDashboardMiniAppView.xaml` | 75 | 74.7 % | Stanislav Kaška 13; David Zeman 6 |
| `EDISONMAIN2.Tests/FavoritesAndUsageTests.cs` | 343 | 94.5 % | David Zeman 19 |
| `EDControls.Tests/EDFilterComboBoxCommitTests.cs` | 267 | 93.3 % | Jan Miesbauer 18 |
| `EDControls.Tests/EDListParsingTests.cs` | 236 | 92.4 % | Jan Miesbauer 18 |
| `EDControls/dotnet/EDList/EDListFilter.cs` | 24 | 25.0 % | Jan Miesbauer 18 |
| `EDISON2.IntegrationTests/TelemetryTests.cs` | 73 | 75.3 % | David Zeman 18 |
| `EDControls.Tests/AccessTableTests.cs` | 50 | 66.0 % | David Zeman 17 |
| `EDControls/dotnet/EDViewModel/PopupDisplayer.cs` | 85 | 80.0 % | David Zeman 13; Jan Miesbauer 2; Stanislav Kaška 2 |
| `EDISONMAIN2/dotnet/Windows/MiniAppGalleryWindow/MiniAppGalleryWindow.xaml.cs` | 19 | 10.5 % | David Zeman 17 |
| `EDControls/dotnet/EDList/EDListController.cs` | 214 | 92.5 % | Jan Miesbauer 16 |
| `EDISONMAIN2.MiniApps/dotnet/IMiniAppHeader.cs` | 20 | 20.0 % | David Zeman 11; Stanislav Kaška 5 |
| `EDISONMAIN2/dotnet/MiniApps/MiniAppAccess.cs` | 21 | 23.8 % | David Zeman 13; Stanislav Kaška 3 |
| `EDISONMAIN2/dotnet/Windows/EdisonMainWindow/ShellDialogs.cs` | 81 | 80.2 % | David Zeman 12; Jiří Krhánek 4 |
| `EDControls.Tests/MlineEnvironmentTests.cs` | 52 | 71.2 % | David Zeman 15 |
| `EDControls/dotnet/EDFilter/CLAUDE.md` | 51 | 70.6 % | David Zeman 10; Stanislav Kaška 5 |
| `EDControls/dotnet/EDList/ListColumnType.cs` | 17 | 11.8 % | Jan Miesbauer 15 |
| `EDControls/dotnet/EdisonLaunchArgs.cs` | 155 | 90.3 % | David Zeman 15 |
| `EDControls/dotnet/ErrorReporting/ErrorReportBuilder.cs` | 176 | 91.5 % | David Zeman 15 |
| `EDISONMAIN2.LegacyMiniApps/dotnet/LoadingBadge.xaml` | 16 | 6.2 % | Stanislav Kaška 14; David Zeman 1 |
| `EDControls.Tests/ErrorReportTests.cs` | 246 | 94.3 % | David Zeman 14 |
| `EDControls/CACHE/ALVA/EDControls/EDInputForm/EDIFExample.cls` | 247 | 94.3 % | Jan Miesbauer 14 |
| `EDControls.Tests/EDThemeParityTests.cs` | 103 | 87.4 % | David Zeman 13 |
| `EDControls/dotnet/EDFooter/EDFooter.xaml` | 52 | 75.0 % | Jan Miesbauer 13 |
| `EDISONMAIN2.Tests/EdisonMainViewModelImpersonationTests.cs` | 225 | 94.2 % | Jiří Krhánek 13 |
| `EDISONMAIN2.Tests/WidgetUrlsTests.cs` | 52 | 75.0 % | David Zeman 13 |
| `EDControls/dotnet/EDInputForm/Item.cs` | 67 | 82.1 % | Jan Miesbauer 12 |
| `EDControls/dotnet/ErrorReporting/MlineEnvironment.cs` | 62 | 80.6 % | David Zeman 12 |
| `EDISONMAIN2.Tests/DashboardDataTests.cs` | 200 | 94.0 % | Miroslav Mráz 12 |
| `EDISONMAIN2/dotnet/Desktop/TileGridPanel.cs` | 64 | 81.2 % | David Zeman 12 |
| `EDISONMAIN2/dotnet/Startup/SessionOpener.cs` | 211 | 94.3 % | David Zeman 12 |
| `EDControls.Tests/EDListControllerTests.cs` | 216 | 94.9 % | Jan Miesbauer 11 |
| `EDControls/dotnet/EDFilter/EDFilterCombo.xaml` | 19 | 42.1 % | Jan Miesbauer 7; Stanislav Kaška 4 |
| `EDControls/dotnet/EDList/CLAUDE.md` | 56 | 80.4 % | Jan Miesbauer 9; David Zeman 2 |
| `EDControls/dotnet/UserPrefs/NullUserPrefsService.cs` | 14 | 21.4 % | Jan Miesbauer 11 |
| `EDISON2.IntegrationTests/EDISON2.IntegrationTests.csproj` | 45 | 75.6 % | Jan Miesbauer 11 |
| `EDISONMAIN2/dotnet/SupportStrip/CLAUDE.md` | 21 | 47.6 % | David Zeman 11 |
| `docs/deploy.md` | 213 | 94.8 % | David Zeman 8; Jan Miesbauer 3 |
| `EDControls.Tests/LegacyCrashDetailTests.cs` | 64 | 84.4 % | Stanislav Kaška 10 |
| `EDControls.Tests/MLRestExceptionFactory.cs` | 29 | 65.5 % | David Zeman 10 |
| `EDControls.Tests/WindowScopedPopupDisplayerTests.cs` | 83 | 88.0 % | David Zeman 10 |
| `EDControls/dotnet/ErrorReporting/CLAUDE.md` | 68 | 85.3 % | Stanislav Kaška 7; David Zeman 3 |
| `EDControls/dotnet/ErrorReporting/LegacyCrashDetail.cs` | 39 | 74.4 % | Stanislav Kaška 10 |
| `EDISON2.E2ETests/ShellSmokeTests.cs` | 60 | 83.3 % | David Zeman 10 |
| `EDISONMAIN2/dotnet/Windows/EdisonMainWindow/Modules/TreeTab.cs` | 46 | 78.3 % | David Zeman 10 |
| `EDControls/dotnet/EDFooter/EDFooter.xaml.cs` | 128 | 93.0 % | Jan Miesbauer 9 |
| `EDControls/dotnet/EDList/ListColumnAlign.cs` | 10 | 10.0 % | Jan Miesbauer 9 |
| `EDControls/dotnet/EDViewModel/LegacyProcess.cs` | 139 | 93.5 % | David Zeman 9 |
| `EDISONMAIN2.MiniApps/dotnet/EDMiniAppViewModel.cs` | 27 | 66.7 % | David Zeman 9 |
| `EDISONMAIN2.Tests/ModuleIndexTests.cs` | 90 | 90.0 % | David Zeman 9 |
| `EDISONMAIN2/dotnet/Modules/ModuleLaunchabilityCheck.cs` | 88 | 89.8 % | Jan Miesbauer 6; David Zeman 3 |
| `EDISONMAIN2/dotnet/Modules/ModuleTreeLoader.cs` | 80 | 88.8 % | David Zeman 9 |
| `EDISONMAIN2/dotnet/Modules/SessionDataLoader.cs` | 95 | 90.5 % | David Zeman 9 |
| `EDUPDATE2/CLAUDE.md` | 131 | 93.1 % | David Zeman 9 |
| `tools/tests/test-history.tests.ps1` | 155 | 94.2 % | David Zeman 9 |
| `EDControls/CACHE/ALVA/EDControls/EDInputForm/Field.cls` | 51 | 84.3 % | Jan Miesbauer 8 |
| `EDControls/dotnet/EDList/ListSelectionMode.cs` | 9 | 11.1 % | Jan Miesbauer 8 |
| `CLAUDE.md` | 126 | 94.4 % | Jan Miesbauer 4; David Zeman 3 |
| `EDControls/dotnet/EDViewModel/EDErrorPopup.xaml.cs` | 81 | 91.4 % | Stanislav Kaška 7 |
| `EDControls/dotnet/EDViewModel/EDServices.cs` | 131 | 94.7 % | Jan Miesbauer 7 |
| `EDControls/dotnet/MLRestFailure.cs` | 55 | 87.3 % | David Zeman 7 |
| `EDISONMAIN2.Tests/FontZoomWebViewTests.cs` | 133 | 94.7 % | David Zeman 7 |
| `EDISONMAIN2/dotnet/Modules/DesktopShortcutDto.cs` | 54 | 87.0 % | David Zeman 7 |
| `EDISONMAIN2/dotnet/Modules/ModuleIndex.cs` | 58 | 87.9 % | David Zeman 7 |
| `EDISONMAIN2/dotnet/SupportStrip/WidgetUrls.cs` | 30 | 76.7 % | David Zeman 7 |
| `EDControls/dotnet/EDActionInProgress/CLAUDE.md` | 47 | 87.2 % | David Zeman 6 |
| `EDControls/dotnet/EDViewModel/WindowScopedPopupDisplayer.cs` | 27 | 77.8 % | David Zeman 4; Jan Miesbauer 2 |
| `EDISON2.IntegrationTests/CLAUDE.md` | 48 | 87.5 % | Miroslav Mráz 3; Jan Miesbauer 3 |
| `EDISONMAIN2.LegacyMiniApps/dotnet/DashboardListMapper.cs` | 48 | 87.5 % | David Zeman 6 |
| `EDISONMAIN2.LegacyMiniApps/dotnet/LegacyMiniAppTemplates.xaml` | 19 | 68.4 % | David Zeman 3; Stanislav Kaška 3 |
| `EDISONMAIN2.Tests/LoginWindowLogicTests.cs` | 41 | 85.4 % | David Zeman 6 |
| `EDISONMAIN2/dotnet/Startup/SessionLockMode.cs` | 62 | 90.3 % | David Zeman 6 |
| `EDISONMAIN2/dotnet/SupportStrip/WidgetWebView.cs` | 105 | 94.3 % | David Zeman 6 |
| `EDISONMAIN2/dotnet/Windows/LoginWindow/LoginWindowLogic.cs` | 28 | 78.6 % | David Zeman 6 |
| `EDISONMAIN2/dotnet/Windows/EdisonMainWindow/Modules/AgendaSprites.cs` | 62 | 91.9 % | David Zeman 5 |
| `EDControls/CACHE/EDInputForm.inc` | 22 | 81.8 % | Jan Miesbauer 4 |
| `EDControls/dotnet/EDInputForm/CLAUDE.md` | 57 | 93.0 % | Jan Miesbauer 4 |
| `EDControls/dotnet/ErrorReporting/LegacyExitContext.cs` | 6 | 33.3 % | Stanislav Kaška 4 |
| `EDControls/dotnet/SearchNormalization.cs` | 18 | 77.8 % | Jan Miesbauer 4 |
| `EDISONMAIN2.MiniApps/dotnet/MiniAppLook.cs` | 8 | 50.0 % | David Zeman 4 |
| `EDISONMAIN2/dotnet/EDISONMAIN2.csproj` | 62 | 93.5 % | Stanislav Kaška 4 |
| `EDISONMAIN2/dotnet/Startup/StationUpdate.cs` | 40 | 90.0 % | David Zeman 4 |
| `EDISONMAIN2/dotnet/Startup/TransientLocalPrefs.cs` | 27 | 85.2 % | David Zeman 4 |
| `EDISONMAIN2/dotnet/Startup/WinFormsColorPicker.cs` | 49 | 91.8 % | Jan Miesbauer 4 |
| `EDControls/dotnet/EDList/ListColorToBrushConverter.cs` | 15 | 80.0 % | Jan Miesbauer 3 |
| `EDControls/dotnet/EDTheme/CLAUDE.md` | 42 | 92.9 % | David Zeman 2; Jan Miesbauer 1 |
| `EDISON2.E2ETests/ShellLoginTests.cs` | 47 | 93.6 % | David Zeman 3 |
| `EDISONMAIN2/dotnet/MiniApps/MiniAppGlyphs.cs` | 13 | 76.9 % | David Zeman 3 |
| `EDISONMAIN2/dotnet/Startup/Edupdate2Attempt.cs` | 53 | 94.3 % | David Zeman 3 |
| `EDTesting/CACHE/ALVA/EDTesting/ITTelemetry.cls` | 49 | 93.9 % | David Zeman 3 |
| `EDISONMAIN2.MiniApps/dotnet/MiniAppDescriptor.cs` | 35 | 94.3 % | David Zeman 2 |
| `EDISONMAIN2/dotnet/Home/CompanySchemeBrushConverter.cs` | 38 | 94.7 % | David Zeman 2 |
| `EDControls/dotnet/EDViewModel/EDPopupButtons.cs` | 7 | 85.7 % | Jan Miesbauer 1 |
| `EDISONMAIN2/dotnet/Modules/IModuleTreeLoader.cs` | 14 | 92.9 % | David Zeman 1 |
| `EDISONMAIN2/dotnet/Modules/InternalDiagnostics.cs` | 13 | 92.3 % | David Zeman 1 |

## Cizí soubory

| Soubor | Řádky | Autor | Ostatní |
| --- | ---: | ---: | --- |
| `EDISONMAIN2.Tests/ConnectionSecurityTests.cs` | 706 | 0.3 % | Jiří Krhánek 704 |
| `EDISONMAIN2/dotnet/Windows/ConnectionSecurityWindow/ConnectionSecurityViewModel.cs` | 561 | 0.7 % | Jiří Krhánek 557 |
| `EDISONMAIN2.Tests/HomePageTests.cs` | 516 | 3.1 % | David Zeman 410; Stanislav Kaška 90 |
| `EDISONMAIN2.Tests/UdrzbaStatistikaMiniAppViewModelTests.cs` | 485 | 0.0 % | David Zeman 309; Miroslav Mráz 175; Stanislav Kaška 1 |
| `EDISONMAIN2.LegacyMiniApps/dotnet/UdrzbaStatistikaMiniAppViewModel.cs` | 326 | 0.3 % | David Zeman 262; Miroslav Mráz 60; Stanislav Kaška 3 |
| `EDISONMAIN2/CACHE/ALVA/EDISONMAIN2/API/Desktop.cls` | 311 | 1.0 % | David Zeman 308 |
| `EDISONMAIN2/dotnet/Startup/SessionRecovery.cs` | 274 | 0.0 % | David Zeman 274 |
| `EDISONMAIN2.Tests/CloudLoginTests.cs` | 272 | 1.1 % | David Zeman 269 |
| `tools/EdisonZurnalMcp/Program.cs` | 266 | 0.0 % | Jan Miesbauer 266 |
| `EDISONMAIN2.Tests/DashboardTableWindowTests.cs` | 260 | 0.0 % | Stanislav Kaška 260 |
| `EDControls/dotnet/EDLogo/CubeAssembly.cs` | 242 | 1.2 % | David Zeman 239 |
| `EDISONMAIN2.Tests/ServerSessionEndRecoveryTests.cs` | 243 | 2.5 % | David Zeman 237 |
| `EDISONMAIN2.Tests/SessionRecoveryTests.cs` | 229 | 0.0 % | David Zeman 229 |
| `tools/run-on-hidden-desktop.ps1` | 229 | 0.0 % | David Zeman 229 |
| `EDISONMAIN2.LegacyMiniApps/dotnet/FilteredDashboardMiniAppViewModel.cs` | 225 | 1.3 % | Stanislav Kaška 221; David Zeman 1 |
| `EDISONMAIN2.Tests/FilteredDashboardMiniAppViewModelTests.cs` | 215 | 1.9 % | Stanislav Kaška 211 |
| `EDControls/dotnet/EDFilter/EDFilterMultiCombo.xaml.cs` | 211 | 0.5 % | David Zeman 204; Jan Miesbauer 5; Stanislav Kaška 1 |
| `EDISONMAIN2.LegacyMiniApps/dotnet/UdrzbaStatistikaMiniAppView.xaml` | 211 | 0.5 % | David Zeman 194; Miroslav Mráz 14; Stanislav Kaška 2 |
| `EDISONMAIN2/dotnet/Windows/ConnectionSecurityWindow/ConnectionSecurityLogic.cs` | 208 | 0.0 % | Jiří Krhánek 208 |
| `EDISONMAIN2/dotnet/Windows/ConnectionSecurityWindow/ConnectionSecurityServer.cs` | 206 | 0.0 % | Jiří Krhánek 206 |
| `EDISONMAIN2.Tests/CloudModuleTests.cs` | 212 | 3.8 % | David Zeman 204 |
| `EDISONMAIN2/dotnet/Windows/EdisonMainWindow/EdisonMainWindow.TreePanel.cs` | 204 | 1.5 % | David Zeman 201 |
| `EDControls/dotnet/EDLogo/EDLogo.xaml.cs` | 189 | 3.2 % | David Zeman 183 |
| `EDControls.Tests/CubeAssemblyTests.cs` | 174 | 0.0 % | David Zeman 174 |
| `EDISONMAIN2.LegacyMiniApps/dotnet/DashboardTableWindow.cs` | 168 | 1.2 % | Stanislav Kaška 166 |
| `tools/EdisonZurnalMcp/Zurnal.cs` | 162 | 0.0 % | Jan Miesbauer 162 |
| `EDISONMAIN2.Tests/FilteredDashboardMiniAppViewTests.cs` | 165 | 2.4 % | Stanislav Kaška 148; Miroslav Mráz 13 |
| `EDISON2.IntegrationTests/UdrzbaStatistikaTests.cs` | 158 | 0.0 % | David Zeman 121; Miroslav Mráz 37 |
| `EDISONMAIN2.Tests/AgendaAccentsTests.cs` | 166 | 4.8 % | David Zeman 154; Stanislav Kaška 4 |
| `EDISON2.IntegrationTests/VozidlaPrehledyTests.cs` | 149 | 2.0 % | Miroslav Mráz 143; Stanislav Kaška 3 |
| `EDISONMAIN2/dotnet/Startup/NetworkAddressWatch.cs` | 146 | 0.0 % | David Zeman 146 |
| `EDISONMAIN2/dotnet/Desktop/AgendaAccents.cs` | 145 | 0.7 % | David Zeman 144 |
| `EDISONMAIN2/dotnet/Windows/ConnectionSecurityWindow/ConnectionSecurityWindow.xaml` | 149 | 4.7 % | Jiří Krhánek 139; David Zeman 3 |
| `EDISONMAIN2/dotnet/MiniApps/MiniAppCard.cs` | 142 | 4.2 % | David Zeman 129; Stanislav Kaška 7 |
| `EDControls.Tests/GlyphIconTests.cs` | 135 | 0.7 % | David Zeman 134 |
| `EDControls/dotnet/EDIcons/GlyphIcon.cs` | 134 | 0.0 % | David Zeman 134 |
| `EDISON2.IntegrationTests/MzdyPrehledyTests.cs` | 135 | 2.2 % | Stanislav Kaška 132 |
| `EDISONMAIN2.Tests/EdisonMainWindowCloseTests.cs` | 130 | 0.0 % | David Zeman 130 |
| `EDControls.Tests/GlyphResourceTests.cs` | 127 | 1.6 % | David Zeman 125 |
| `EDControls.Tests/EDInputFormSearchSynonymsTests.cs` | 129 | 3.9 % | Jan Miesbauer 124 |
| `EDControls/dotnet/EDFilter/EDFilterPeriod.xaml.cs` | 124 | 0.0 % | David Zeman 123; Stanislav Kaška 1 |
| `EDISON2.IntegrationTests/KontraktDatAgendTests.cs` | 123 | 0.0 % | Jan Miesbauer 123 |
| `EDISONMAIN2.LegacyMiniApps/dotnet/UdrzbaStatistikaData.cs` | 116 | 0.0 % | David Zeman 80; Miroslav Mráz 32; Stanislav Kaška 4 |
| `EDControls.Tests/TabStripPanelTests.cs` | 113 | 0.0 % | David Zeman 113 |
| `EDISONMAIN2.Tests/ObnovaRelaceRevize2Tests.cs` | 110 | 4.5 % | David Zeman 105 |
| `EDControls/dotnet/ErrorReporting/WindowsCrashEvents.cs` | 102 | 0.0 % | Stanislav Kaška 102 |
| `EDISONMAIN2.Tests/EdisonMainWindowSupportPanelTests.cs` | 102 | 2.0 % | David Zeman 100 |
| `EDISONMAIN2.Tests/LaunchTelemetryTests.cs` | 101 | 4.0 % | David Zeman 97 |
| `EDISONMAIN2.Tests/NetworkAddressWatchTests.cs` | 89 | 0.0 % | David Zeman 89 |
| `EDControls.Tests/IconCatalogUsageTests.cs` | 89 | 2.2 % | David Zeman 87 |
| `EDISONMAIN2/dotnet/Windows/EdisonMainWindow/EdisonMainWindow.SupportPanel.cs` | 88 | 2.3 % | David Zeman 86 |
| `tools/tests/run-on-hidden-desktop.tests.ps1` | 85 | 0.0 % | David Zeman 85 |
| `tools/zverejneni-jr/nahraj.ps1` | 84 | 0.0 % | Jan Miesbauer 84 |
| `tools/zverejneni-jr/spust.ps1` | 76 | 0.0 % | Jan Miesbauer 76 |
| `EDControls/dotnet/EDViewModel/EDUsageFlow.cs` | 75 | 0.0 % | David Zeman 75 |
| `EDISONMAIN2/dotnet/Home/ShortcutsRowPanel.cs` | 73 | 0.0 % | Stanislav Kaška 73 |
| `EDISONMAIN2/dotnet/Desktop/TileLook.cs` | 71 | 0.0 % | David Zeman 68; Stanislav Kaška 3 |
| `EDISONMAIN2/dotnet/Home/CompactFonts.cs` | 72 | 1.4 % | David Zeman 71 |
| `EDISONMAIN2/dotnet/Home/CardShapeIcon.cs` | 70 | 1.4 % | David Zeman 69 |
| `EDISONMAIN2.Tests/CardStatusLineTests.cs` | 69 | 1.4 % | Stanislav Kaška 67; David Zeman 1 |
| `EDISONMAIN2.LegacyMiniApps/dotnet/DashboardFilterSpec.cs` | 66 | 0.0 % | Stanislav Kaška 53; Miroslav Mráz 13 |
| `EDISONMAIN2/dotnet/Windows/CloudModuleWindow/CloudWebView.cs` | 68 | 2.9 % | David Zeman 66 |
| `EDControls/dotnet/EDControlStyles/TabStripPanel.cs` | 62 | 0.0 % | David Zeman 62 |
| `EDControls/dotnet/EDIcons/GlyphImage.cs` | 62 | 0.0 % | David Zeman 62 |
| `EDISONMAIN2.LegacyMiniApps/dotnet/MasonryPanel.cs` | 61 | 3.3 % | David Zeman 59 |
| `EDISONMAIN2/dotnet/Modules/TreeCatalog.cs` | 61 | 3.3 % | David Zeman 59 |
| `EDISON2.IntegrationTests/SablonaProTiskTests.cs` | 57 | 0.0 % | Jan Miesbauer 57 |
| `EDControls.Tests/WindowsCrashEventsTests.cs` | 57 | 3.5 % | Stanislav Kaška 55 |
| `EDISONMAIN2.Tests/FakeRecoveryServer.cs` | 54 | 0.0 % | David Zeman 54 |
| `EDISONMAIN2/dotnet/Windows/CloudModuleWindow/CloudModuleWindow.xaml.cs` | 52 | 0.0 % | David Zeman 52 |
| `EDISONMAIN2.Tests/TreeCatalogTests.cs` | 50 | 0.0 % | David Zeman 50 |
| `EDISONMAIN2/dotnet/Windows/CloudModuleWindow/CloudLogin.cs` | 50 | 0.0 % | David Zeman 50 |
| `EDControls/dotnet/EDInputForm/SearchSynonyms.cs` | 46 | 2.2 % | Jan Miesbauer 45 |
| `EDISON2.IntegrationTests/StromSablonTests.cs` | 45 | 0.0 % | Jan Miesbauer 45 |
| `EDISONMAIN2.Tests/ShortcutsRowPanelTests.cs` | 44 | 0.0 % | Stanislav Kaška 42; David Zeman 2 |
| `EDControls/dotnet/EDControlStyles/TrimmedTextToolTip.cs` | 44 | 2.3 % | Jan Miesbauer 43 |
| `EDISONMAIN2/dotnet/Windows/CloudModuleWindow/CloudModuleLauncher.cs` | 43 | 0.0 % | David Zeman 43 |
| `EDISONMAIN2.LegacyMiniApps/dotnet/DashboardWire.cs` | 37 | 0.0 % | David Zeman 19; Stanislav Kaška 11; Miroslav Mráz 7 |
| `EDControls.Tests/ToolTipStyleTests.cs` | 36 | 0.0 % | Jan Miesbauer 36 |
| `EDControls/dotnet/EDFilter/EDFilterMultiCombo.xaml` | 36 | 0.0 % | David Zeman 28; Stanislav Kaška 6; Jan Miesbauer 2 |
| `EDISONMAIN2/dotnet/Home/MiniAppWindow.xaml.cs` | 37 | 2.7 % | David Zeman 36 |
| `EDISONMAIN2/dotnet/Windows/CloudModuleWindow/CloudModuleViewModel.cs` | 35 | 0.0 % | David Zeman 35 |
| `EDISONMAIN2/dotnet/Windows/ConnectionSecurityWindow/ConnectionConfigFiles.cs` | 34 | 0.0 % | Jiří Krhánek 34 |
| `EDControls.Tests/TrimmedTextToolTipTests.cs` | 33 | 0.0 % | Jan Miesbauer 33 |
| `EDControls/dotnet/EDFilter/EDFilterPeriod.xaml` | 34 | 2.9 % | David Zeman 28; Stanislav Kaška 5 |
| `EDISONMAIN2/dotnet/Windows/EdisonMainWindow/LaunchOrigin.cs` | 33 | 0.0 % | David Zeman 33 |
| `EDControls/dotnet/EDFilter/EDFilterDate.xaml.cs` | 32 | 0.0 % | David Zeman 31; Stanislav Kaška 1 |
| `EDISONMAIN2/dotnet/Windows/CloudModuleWindow/CloudTexts.cs` | 33 | 3.0 % | David Zeman 32 |
| `EDControls.Tests/EDPopupMessageTests.cs` | 31 | 0.0 % | Stanislav Kaška 31 |
| `EDISONMAIN2.LegacyMiniApps/dotnet/FilteredDashboardMiniAppView.xaml.cs` | 31 | 0.0 % | Stanislav Kaška 31 |
| `EDISONMAIN2/dotnet/Desktop/RetiredModules.cs` | 29 | 0.0 % | Stanislav Kaška 29 |
| `EDISONMAIN2/dotnet/MiniApps/CardShape.cs` | 29 | 0.0 % | David Zeman 29 |
| `EDControls.Tests/PopupDisplayerSessionEndTests.cs` | 28 | 0.0 % | David Zeman 28 |
| `EDISON2.IntegrationTests/SdileniSablonTests.cs` | 26 | 0.0 % | Jan Miesbauer 26 |
| `EDISONMAIN2/dotnet/Modules/CloudModule.cs` | 27 | 3.7 % | David Zeman 26 |
| `EDISONMAIN2.Tests/DataSharingRegistrationTests.cs` | 25 | 0.0 % | David Zeman 25 |
| `EDControls.Tests/EDInputFormFileFieldTests.cs` | 24 | 0.0 % | Jan Miesbauer 24 |
| `EDISONMAIN2/CACHE/ALVA/EDISONMAIN2/API/SdileniDat.cls` | 24 | 0.0 % | David Zeman 24 |
| `EDISONMAIN2/dotnet/Windows/CloudModuleWindow/CloudModuleWindow.xaml` | 23 | 0.0 % | David Zeman 22; Jan Miesbauer 1 |
| `EDISONMAIN2/dotnet/Windows/ConnectionSecurityWindow/ConnectionSecurityWindow.xaml.cs` | 17 | 0.0 % | Jiří Krhánek 17 |
| `EDControls/dotnet/EDFilter/EDFilterDate.xaml` | 16 | 0.0 % | David Zeman 8; Stanislav Kaška 6; Jan Miesbauer 2 |
| `EDControls/dotnet/EDList/ListIconKeyToImageConverter.cs` | 15 | 0.0 % | Jan Miesbauer 15 |
| `EDISONMAIN2.LegacyMiniApps/dotnet/LoadingBadge.xaml.cs` | 15 | 0.0 % | Stanislav Kaška 13; Jan Miesbauer 2 |
| `EDControls/dotnet/EDControlStyles/LastColumnConverter.cs` | 14 | 0.0 % | Stanislav Kaška 14 |
| `EDControls/dotnet/EDComponentToolbar/Converters.cs` | 13 | 0.0 % | Jan Miesbauer 13 |
| `EDControls/dotnet/EDIcons/GlyphTone.cs` | 11 | 0.0 % | David Zeman 11 |
| `EDControls/dotnet/EDLogo/EDLogoAnimationMode.cs` | 11 | 0.0 % | David Zeman 11 |
| `EDISONMAIN2.MiniApps/dotnet/ITableWindowMiniApp.cs` | 11 | 0.0 % | Stanislav Kaška 11 |
| `tools/EdisonZurnalMcp/EdisonZurnalMcp.csproj` | 11 | 0.0 % | Jan Miesbauer 11 |
| `EDISONMAIN2.LegacyMiniApps/dotnet/UdrzbaStatistikaMiniAppView.xaml.cs` | 9 | 0.0 % | David Zeman 9 |
| `EDISONMAIN2/dotnet/Home/CardStatusLine.xaml.cs` | 6 | 0.0 % | Stanislav Kaška 6 |
