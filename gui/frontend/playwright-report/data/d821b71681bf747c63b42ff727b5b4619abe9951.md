# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: default-encounter.spec.ts >> Default Encounter E2E >> switches language to EN
- Location: e2e\default-encounter.spec.ts:104:3

# Error details

```
Error: locator.click: Error: strict mode violation: locator('role=banner').locator('button:has-text("ES")') resolved to 2 elements:
    1) <button role="tab" aria-selected="false" class="px-3 py-1 rounded text-sm transition">Resultados</button> aka getByRole('banner').getByRole('tab', { name: 'Resultados' })
    2) <button aria-pressed="true" class="px-2 py-1 text-xs rounded transition">ES</button> aka getByRole('banner').getByRole('button', { name: 'ES' })

Call log:
  - waiting for locator('role=banner').locator('button:has-text("ES")')

```

# Page snapshot

```yaml
- generic [ref=e3]:
  - banner [ref=e4]:
    - generic [ref=e5]:
      - heading "DnD Sim" [level=1] [ref=e6]
      - tablist "Pestañas principales" [ref=e7]:
        - tab "Encuentro" [selected] [ref=e8] [cursor=pointer]
        - tab "Resultados" [ref=e9] [cursor=pointer]
    - generic [ref=e10]:
      - group "Idioma" [ref=e11]:
        - button "ES" [pressed] [ref=e12] [cursor=pointer]
        - button "EN" [ref=e13] [cursor=pointer]
      - button "Cambiar a tema claro" [ref=e14] [cursor=pointer]
      - generic [ref=e21]:
        - button "Guardar" [disabled] [ref=e22]
        - button "SIMULAR" [disabled] [ref=e23]
  - main [ref=e24]:
    - generic [ref=e25]:
      - generic [ref=e26]:
        - heading "DnD Sim" [level=1] [ref=e27]
        - tablist "Pestañas principales" [ref=e28]:
          - tab "Encuentro" [selected] [ref=e29] [cursor=pointer]
          - tab "Resultados" [ref=e30] [cursor=pointer]
        - generic [ref=e31]:
          - group "Idioma" [ref=e32]:
            - button "ES" [ref=e33] [cursor=pointer]
            - button "EN" [ref=e34] [cursor=pointer]
          - button "Guardar" [ref=e35] [cursor=pointer]
          - button "SIMULAR" [ref=e36] [cursor=pointer]
      - main [ref=e37]:
        - generic [ref=e38]:
          - region "GRUPO (0/10)" [ref=e39]:
            - generic [ref=e40]:
              - generic [ref=e41]:
                - heading "GRUPO (0/10)" [level=2] [ref=e42]:
                  - text: GRUPO
                  - generic [ref=e43]: (0/10)
                - button "+ PJ" [ref=e44] [cursor=pointer]
              - group "Modo" [ref=e45]:
                - generic [ref=e46]:
                  - radio "Manual" [ref=e47]
                  - generic [ref=e48]: Manual
                - generic [ref=e49]:
                  - radio "Aleatorio" [checked] [ref=e50]
                  - generic [ref=e51]: Aleatorio
                - generic [ref=e52]:
                  - radio "Diverso" [ref=e53]
                  - generic [ref=e54]: Diverso
                - generic [ref=e55]:
                  - radio "Por clase" [ref=e56]
                  - generic [ref=e57]: Por clase
                - generic [ref=e58]:
                  - radio "Por subclase" [ref=e59]
                  - generic [ref=e60]: Por subclase
              - paragraph [ref=e62]: "Sin personajes. Pulsa \"{add}\" para añadir."
          - region "ENEMIGOS (0/20)" [ref=e63]:
            - generic [ref=e64]:
              - heading "ENEMIGOS (0/20)" [level=2] [ref=e66]:
                - text: ENEMIGOS
                - generic [ref=e67]: (0/20)
              - generic [ref=e68]:
                - textbox "Buscar monstruo..." [ref=e69]
                - generic [ref=e70]:
                  - combobox [ref=e71]:
                    - option "CR" [selected]
                    - option "0"
                    - option "0.125"
                    - option "0.25"
                    - option "0.5"
                    - option "1"
                    - option "2"
                    - option "3"
                    - option "4"
                    - option "5"
                    - option "6"
                    - option "10"
                    - option "13"
                    - option "17"
                    - option "21"
                    - option "23"
                    - option "30"
                  - combobox [ref=e72]:
                    - option "Tipo" [selected]
                    - option "Beast"
                    - option "Celestial"
                    - option "Construct"
                    - option "Dragon"
                    - option "Elemental"
                    - option "Fey"
                    - option "Fiend"
                    - option "Giant"
                    - option "Humanoid"
                    - option "Monstrosity"
                    - option "Undead"
                  - combobox [ref=e73]:
                    - option "Tamaño" [selected]
                    - option "Gargantuan"
                    - option "Huge"
                    - option "Large"
                    - option "Medium"
                    - option "Medium or small"
                    - option "Small"
                    - option "Tiny"
              - generic [ref=e74]:
                - button "Adult Red Dragon CR 17 dragon / Huge HP 256 CA 19 ⚔️" [ref=e75] [cursor=pointer]:
                  - generic [ref=e76]:
                    - generic [ref=e77]: Adult Red Dragon
                    - generic [ref=e78]: CR 17
                  - generic [ref=e79]:
                    - generic [ref=e80]: dragon / Huge
                    - generic [ref=e81]: HP 256
                    - generic [ref=e82]: CA 19
                    - generic [ref=e83]: ⚔️
                - button "Boar CR 0.25 beast / Medium HP 13 CA 11" [ref=e84] [cursor=pointer]:
                  - generic [ref=e85]:
                    - generic [ref=e86]: Boar
                    - generic [ref=e87]: CR 0.25
                  - generic [ref=e88]:
                    - generic [ref=e89]: beast / Medium
                    - generic [ref=e90]: HP 13
                    - generic [ref=e91]: CA 11
                - button "Chimera CR 6 monstrosity / Large HP 114 CA 14" [ref=e92] [cursor=pointer]:
                  - generic [ref=e93]:
                    - generic [ref=e94]: Chimera
                    - generic [ref=e95]: CR 6
                  - generic [ref=e96]:
                    - generic [ref=e97]: monstrosity / Large
                    - generic [ref=e98]: HP 114
                    - generic [ref=e99]: CA 14
                - button "Constrictor Snake CR 0.25 beast / Large HP 13 CA 13" [ref=e100] [cursor=pointer]:
                  - generic [ref=e101]:
                    - generic [ref=e102]: Constrictor Snake
                    - generic [ref=e103]: CR 0.25
                  - generic [ref=e104]:
                    - generic [ref=e105]: beast / Large
                    - generic [ref=e106]: HP 13
                    - generic [ref=e107]: CA 13
                - button "Deer CR 0 beast / Medium HP 4 CA 13" [ref=e108] [cursor=pointer]:
                  - generic [ref=e109]:
                    - generic [ref=e110]: Deer
                    - generic [ref=e111]: CR 0
                  - generic [ref=e112]:
                    - generic [ref=e113]: beast / Medium
                    - generic [ref=e114]: HP 4
                    - generic [ref=e115]: CA 13
                - button "Deva CR 10 celestial / Medium HP 229 CA 17" [ref=e116] [cursor=pointer]:
                  - generic [ref=e117]:
                    - generic [ref=e118]: Deva
                    - generic [ref=e119]: CR 10
                  - generic [ref=e120]:
                    - generic [ref=e121]: celestial / Medium
                    - generic [ref=e122]: HP 229
                    - generic [ref=e123]: CA 17
                - button "Earth Elemental CR 5 elemental / Large HP 147 CA 17" [ref=e124] [cursor=pointer]:
                  - generic [ref=e125]:
                    - generic [ref=e126]: Earth Elemental
                    - generic [ref=e127]: CR 5
                  - generic [ref=e128]:
                    - generic [ref=e129]: elemental / Large
                    - generic [ref=e130]: HP 147
                    - generic [ref=e131]: CA 17
                - button "Elephant CR 4 beast / Huge HP 76 CA 12" [ref=e132] [cursor=pointer]:
                  - generic [ref=e133]:
                    - generic [ref=e134]: Elephant
                    - generic [ref=e135]: CR 4
                  - generic [ref=e136]:
                    - generic [ref=e137]: beast / Huge
                    - generic [ref=e138]: HP 76
                    - generic [ref=e139]: CA 12
                - button "Fire Elemental CR 5 elemental / Large HP 93 CA 13" [ref=e140] [cursor=pointer]:
                  - generic [ref=e141]:
                    - generic [ref=e142]: Fire Elemental
                    - generic [ref=e143]: CR 5
                  - generic [ref=e144]:
                    - generic [ref=e145]: elemental / Large
                    - generic [ref=e146]: HP 93
                    - generic [ref=e147]: CA 13
                - button "Gargoyle CR 2 elemental / Medium HP 67 CA 15" [ref=e148] [cursor=pointer]:
                  - generic [ref=e149]:
                    - generic [ref=e150]: Gargoyle
                    - generic [ref=e151]: CR 2
                  - generic [ref=e152]:
                    - generic [ref=e153]: elemental / Medium
                    - generic [ref=e154]: HP 67
                    - generic [ref=e155]: CA 15
                - button "Ghost CR 4 undead / Medium HP 45 CA 11" [ref=e156] [cursor=pointer]:
                  - generic [ref=e157]:
                    - generic [ref=e158]: Ghost
                    - generic [ref=e159]: CR 4
                  - generic [ref=e160]:
                    - generic [ref=e161]: undead / Medium
                    - generic [ref=e162]: HP 45
                    - generic [ref=e163]: CA 11
                - button "Ghoul CR 1 undead / Medium HP 22 CA 12" [ref=e164] [cursor=pointer]:
                  - generic [ref=e165]:
                    - generic [ref=e166]: Ghoul
                    - generic [ref=e167]: CR 1
                  - generic [ref=e168]:
                    - generic [ref=e169]: undead / Medium
                    - generic [ref=e170]: HP 22
                    - generic [ref=e171]: CA 12
                - button "Giant Constrictor Snake CR 2 beast / Huge HP 60 CA 12" [ref=e172] [cursor=pointer]:
                  - generic [ref=e173]:
                    - generic [ref=e174]: Giant Constrictor Snake
                    - generic [ref=e175]: CR 2
                  - generic [ref=e176]:
                    - generic [ref=e177]: beast / Huge
                    - generic [ref=e178]: HP 60
                    - generic [ref=e179]: CA 12
                - button "Giant Spider CR 1 beast / Large HP 26 CA 14" [ref=e180] [cursor=pointer]:
                  - generic [ref=e181]:
                    - generic [ref=e182]: Giant Spider
                    - generic [ref=e183]: CR 1
                  - generic [ref=e184]:
                    - generic [ref=e185]: beast / Large
                    - generic [ref=e186]: HP 26
                    - generic [ref=e187]: CA 14
                - button "Gladiator CR 5 humanoid / Medium or small HP 112 CA 16" [ref=e188] [cursor=pointer]:
                  - generic [ref=e189]:
                    - generic [ref=e190]: Gladiator
                    - generic [ref=e191]: CR 5
                  - generic [ref=e192]:
                    - generic [ref=e193]: humanoid / Medium or small
                    - generic [ref=e194]: HP 112
                    - generic [ref=e195]: CA 16
                - button "Goblin Boss CR 1 fey / Small HP 21 CA 17" [ref=e196] [cursor=pointer]:
                  - generic [ref=e197]:
                    - generic [ref=e198]: Goblin Boss
                    - generic [ref=e199]: CR 1
                  - generic [ref=e200]:
                    - generic [ref=e201]: fey / Small
                    - generic [ref=e202]: HP 21
                    - generic [ref=e203]: CA 17
                - button "Goblin Minion CR 0.125 fey / Small HP 7 CA 12" [ref=e204] [cursor=pointer]:
                  - generic [ref=e205]:
                    - generic [ref=e206]: Goblin Minion
                    - generic [ref=e207]: CR 0.125
                  - generic [ref=e208]:
                    - generic [ref=e209]: fey / Small
                    - generic [ref=e210]: HP 7
                    - generic [ref=e211]: CA 12
                - button "Hyena CR 0 beast / Medium HP 5 CA 11" [ref=e212] [cursor=pointer]:
                  - generic [ref=e213]:
                    - generic [ref=e214]: Hyena
                    - generic [ref=e215]: CR 0
                  - generic [ref=e216]:
                    - generic [ref=e217]: beast / Medium
                    - generic [ref=e218]: HP 5
                    - generic [ref=e219]: CA 11
                - button "Kraken CR 23 monstrosity / Gargantuan HP 481 CA 18 ⚔️" [ref=e220] [cursor=pointer]:
                  - generic [ref=e221]:
                    - generic [ref=e222]: Kraken
                    - generic [ref=e223]: CR 23
                  - generic [ref=e224]:
                    - generic [ref=e225]: monstrosity / Gargantuan
                    - generic [ref=e226]: HP 481
                    - generic [ref=e227]: CA 18
                    - generic [ref=e228]: ⚔️
                - button "Lich CR 21 undead / Medium HP 315 CA 20 ⚔️" [ref=e229] [cursor=pointer]:
                  - generic [ref=e230]:
                    - generic [ref=e231]: Lich
                    - generic [ref=e232]: CR 21
                  - generic [ref=e233]:
                    - generic [ref=e234]: undead / Medium
                    - generic [ref=e235]: HP 315
                    - generic [ref=e236]: CA 20
                    - generic [ref=e237]: ⚔️
          - region "SIMULACIÓN" [ref=e238]:
            - generic [ref=e239]:
              - heading "SIMULACIÓN" [level=2] [ref=e240]
              - generic [ref=e241]:
                - generic [ref=e242]:
                  - text: Combates
                  - generic [ref=e243]:
                    - slider [ref=e244]: "1000"
                    - spinbutton [ref=e245]: "1000"
                  - generic [ref=e246]:
                    - button "100" [ref=e247] [cursor=pointer]
                    - button "1k" [ref=e248] [cursor=pointer]
                    - button "5k" [ref=e249] [cursor=pointer]
                    - button "10k" [ref=e250] [cursor=pointer]
                - generic [ref=e251]:
                  - generic [ref=e252]:
                    - generic [ref=e253]: Semilla
                    - button "Semilla" [ref=e254] [cursor=pointer]: Aleatoria
                  - spinbutton [ref=e255]: "1"
                - generic [ref=e256]:
                  - checkbox "Ver primer combate" [checked] [ref=e257]
                  - generic [ref=e258]: Ver primer combate
                - group [ref=e259]:
                  - generic "Comportamiento de la IA" [ref=e260]
                - button "SIMULAR" [ref=e262] [cursor=pointer]
                - generic [ref=e263]:
                  - generic [ref=e264]: "Tiempo est.: {{time}} 12s"
                  - generic [ref=e265]: "Catálogo: {{status}} ✓"
```

# Test source

```ts
  6   |   await page.waitForSelector('role=banner >> text=Encuentro', { timeout: 90000 });
  7   |   // Verificación adicional: i18n inicializado
  8   |   await page.waitForFunction(() => window.__I18N__?.isInitialized === true, { timeout: 10000 });
  9   |   // Pequeña pausa extra para asegurar hidratación completa
  10  |   await page.waitForTimeout(500);
  11  | }
  12  | 
  13  | test.describe('Default Encounter E2E', () => {
  14  |   test.beforeEach(async ({ page }) => {
  15  |     // Pre-setea locale en localStorage para evitar detección navigator (race condition)
  16  |     await page.addInitScript(() => {
  17  |       localStorage.setItem('i18nextLng', 'es');
  18  |     });
  19  |     await page.goto('/');
  20  |     await page.waitForLoadState('networkidle');
  21  |     await waitForHydration(page);
  22  |   });
  23  | 
  24  |   test('loads encounter screen with default empty state', async ({ page }) => {
  25  |     // Check banner header tabs (únicos en banner)
  26  |     await expect(page.locator('role=banner >> text=Encuentro')).toBeVisible();
  27  |     await expect(page.locator('role=banner >> text=Resultados')).toBeVisible();
  28  |     
  29  |     // Check Party zone - empty state
  30  |     await expect(page.locator('text=GRUPO')).toBeVisible();
  31  |     await expect(page.locator('text=Sin personajes. Pulsa "{add}" para añadir.')).toBeVisible();
  32  |     
  33  |     // Check Enemies zone - catálogo carga automáticamente, verificar que hay monstruos
  34  |     await expect(page.locator('text=ENEMIGOS (0/20)')).toBeVisible();
  35  |     // El catálogo carga automáticamente, verificar que hay monstruos en la lista
  36  |     await expect(page.locator('text=Adult Red Dragon')).toBeVisible({ timeout: 10000 });
  37  |     
  38  |     // Check Simulation zone
  39  |     await expect(page.locator('text=SIMULACIÓN')).toBeVisible();
  40  |     await expect(page.locator('input[type="range"][max="100000"]')).toBeVisible();
  41  |   });
  42  | 
  43  |   test('generates random party via API', async ({ page }) => {
  44  |     // Click generate party button en PartyZone (botón "+ PJ" único en zona partido)
  45  |     await page.locator('section[aria-labelledby="party-title"] >> button:has-text("+ PJ")').click();
  46  |     
  47  |     // Wait for party to be generated (API call)
  48  |     await page.waitForResponse('/api/party/generate');
  49  |     
  50  |     // Check that party members appear
  51  |     await expect(page.locator('text=Nv.')).toBeVisible({ timeout: 10000 });
  52  |     await expect(page.locator('text=HP')).toBeVisible();
  53  |     await expect(page.locator('text=CA')).toBeVisible();
  54  |   });
  55  | 
  56  |   test('searches and adds monsters', async ({ page }) => {
  57  |     // Search for goblin
  58  |     await page.fill('input[placeholder="Buscar monstruo..."]', 'goblin');
  59  |     await page.waitForResponse(/catalog\/monsters/);
  60  |     
  61  |     // Wait for results
  62  |     await expect(page.locator('text=Goblin').first()).toBeVisible({ timeout: 10000 });
  63  |     
  64  |     // Click to add first goblin
  65  |     await page.locator('button:has-text("Goblin")').first().click();
  66  |     
  67  |     // Check enemy appears in selected list (en zona ENEMIGOS)
  68  |     await expect(page.locator('text=ENEMIGOS').locator('..').locator('text=Goblin')).toBeVisible({ timeout: 5000 });
  69  |   });
  70  | 
  71  |   test('runs simulation with default encounter', async ({ page }) => {
  72  |     // First generate a party
  73  |     await page.locator('section[aria-labelledby="party-title"] >> button:has-text("+ PJ")').click();
  74  |     await page.waitForResponse('/api/party/generate');
  75  |     await page.waitForTimeout(1000);
  76  |     
  77  |     // Add some enemies
  78  |     await page.fill('input[placeholder="Buscar monstruo..."]', 'goblin');
  79  |     await page.waitForResponse(/catalog\/monsters/);
  80  |     await page.waitForTimeout(500);
  81  |     
  82  |     // Add 3 goblins
  83  |     const goblinButton = page.locator('button:has-text("Goblin")').first();
  84  |     await goblinButton.click();
  85  |     await page.waitForTimeout(500);
  86  |     await goblinButton.click();
  87  |     await page.waitForTimeout(500);
  88  |     await goblinButton.click();
  89  |     await page.waitForTimeout(500);
  90  |     
  91  |     // Check SIMULAR button is enabled - use the one in the banner header (not disabled)
  92  |     await expect(page.locator('role=banner >> button:has-text("SIMULAR")')).toBeEnabled();
  93  |     
  94  |     // Start simulation - click banner header SIMULAR button
  95  |     await page.locator('role=banner >> button:has-text("SIMULAR")').click();
  96  |     
  97  |     // Wait for simulation to start (SSE connection)
  98  |     await page.waitForResponse('/api/simulate');
  99  |     
  100 |     // Wait for polling to show progress or completion
  101 |     await expect(page.locator('text=Ejecutando...').or(page.locator('text=running')).or(page.locator('text=En curso'))).toBeVisible({ timeout: 30000 });
  102 |   });
  103 | 
  104 |   test('switches language to EN', async ({ page }) => {
  105 |     // Click language selector - use the ES button in BANNER header
> 106 |     await page.locator('role=banner >> button:has-text("ES")').click();
      |                                                                ^ Error: locator.click: Error: strict mode violation: locator('role=banner').locator('button:has-text("ES")') resolved to 2 elements:
  107 |     await page.locator('role=banner >> text=EN').click();
  108 |     
  109 |     // Esperar a que cambie el idioma (textos en inglés)
  110 |     await page.waitForSelector('text=PARTY', { timeout: 10000 });
  111 |     
  112 |     await expect(page.locator('text=PARTY')).toBeVisible();
  113 |     await expect(page.locator('text=ENEMIES')).toBeVisible();
  114 |     await expect(page.locator('text=SIMULATION')).toBeVisible();
  115 |   });
  116 | 
  117 |   test('switches theme', async ({ page }) => {
  118 |     // Get initial theme
  119 |     const initialBg = await page.locator('body').evaluate(el => getComputedStyle(el).backgroundColor);
  120 |     
  121 |     // Click theme toggle (should be a button with sun/moon icon)
  122 |     await page.click('button[aria-label*="tema" i], button[aria-label*="theme" i]');
  123 |     
  124 |     // Wait for theme change
  125 |     await page.waitForTimeout(500);
  126 |     
  127 |     const newBg = await page.locator('body').evaluate(el => getComputedStyle(el).backgroundColor);
  128 |     
  129 |     // Background should change (different color)
  130 |     expect(newBg).not.toBe(initialBg);
  131 |   });
  132 | });
```