# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: default-encounter.spec.ts >> Default Encounter E2E >> generates random party via API
- Location: e2e\default-encounter.spec.ts:43:3

# Error details

```
Error: expect(locator).toBeVisible() failed

Locator: locator('text=Nv.')
Expected: visible
Timeout: 10000ms
Error: element(s) not found

Call log:
  - Expect "toBeVisible" locator('text=Nv.') with timeout 10000ms
  - waiting for locator('text=Nv.')

```

```yaml
- banner:
  - heading "DnD Sim" [level=1]
  - tablist "Pestañas principales":
    - tab "Encuentro" [selected]
    - tab "Resultados"
  - group "Idioma":
    - button "ES" [pressed]
    - button "EN"
  - button "Cambiar a tema claro":
    - img
  - button "Guardar" [disabled]
  - button "SIMULAR" [disabled]
- main:
  - heading "DnD Sim" [level=1]
  - tablist "Pestañas principales":
    - tab "Encuentro" [selected]
    - tab "Resultados"
  - group "Idioma":
    - button "ES"
    - button "EN"
  - button "Guardar"
  - button "SIMULAR"
  - main:
    - region "GRUPO (0/10)":
      - heading "GRUPO (0/10)" [level=2]
      - button "+ PJ"
      - group "Modo":
        - radio "Manual"
        - text: Manual
        - radio "Aleatorio" [checked]
        - text: Aleatorio
        - radio "Diverso"
        - text: Diverso
        - radio "Por clase"
        - text: Por clase
        - radio "Por subclase"
        - text: Por subclase
      - paragraph: "Sin personajes. Pulsa \"{add}\" para añadir."
    - region "ENEMIGOS (0/20)":
      - heading "ENEMIGOS (0/20)" [level=2]
      - textbox "Buscar monstruo..."
      - combobox:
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
      - combobox:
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
      - combobox:
        - option "Tamaño" [selected]
        - option "Gargantuan"
        - option "Huge"
        - option "Large"
        - option "Medium"
        - option "Medium or small"
        - option "Small"
        - option "Tiny"
      - button "Adult Red Dragon CR 17 dragon / Huge HP 256 CA 19 ⚔️"
      - button "Boar CR 0.25 beast / Medium HP 13 CA 11"
      - button "Chimera CR 6 monstrosity / Large HP 114 CA 14"
      - button "Constrictor Snake CR 0.25 beast / Large HP 13 CA 13"
      - button "Deer CR 0 beast / Medium HP 4 CA 13"
      - button "Deva CR 10 celestial / Medium HP 229 CA 17"
      - button "Earth Elemental CR 5 elemental / Large HP 147 CA 17"
      - button "Elephant CR 4 beast / Huge HP 76 CA 12"
      - button "Fire Elemental CR 5 elemental / Large HP 93 CA 13"
      - button "Gargoyle CR 2 elemental / Medium HP 67 CA 15"
      - button "Ghost CR 4 undead / Medium HP 45 CA 11"
      - button "Ghoul CR 1 undead / Medium HP 22 CA 12"
      - button "Giant Constrictor Snake CR 2 beast / Huge HP 60 CA 12"
      - button "Giant Spider CR 1 beast / Large HP 26 CA 14"
      - button "Gladiator CR 5 humanoid / Medium or small HP 112 CA 16"
      - button "Goblin Boss CR 1 fey / Small HP 21 CA 17"
      - button "Goblin Minion CR 0.125 fey / Small HP 7 CA 12"
      - button "Hyena CR 0 beast / Medium HP 5 CA 11"
      - button "Kraken CR 23 monstrosity / Gargantuan HP 481 CA 18 ⚔️"
      - button "Lich CR 21 undead / Medium HP 315 CA 20 ⚔️"
    - region "SIMULACIÓN":
      - heading "SIMULACIÓN" [level=2]
      - text: Combates
      - slider: "1000"
      - spinbutton: "1000"
      - button "100"
      - button "1k"
      - button "5k"
      - button "10k"
      - text: Semilla
      - button "Semilla": Aleatoria
      - spinbutton: "1"
      - checkbox "Ver primer combate" [checked]
      - text: Ver primer combate
      - group: Comportamiento de la IA
      - button "SIMULAR"
      - text: "Tiempo est.: {{time}} 12s Catálogo: {{status}} ✓"
```

# Test source

```ts
  1   | import { test, expect } from '@playwright/test';
  2   | 
  3   | // Helper: espera a que la app hidrate (i18n inicializado + textos traducidos)
  4   | async function waitForHydration(page) {
  5   |   // Espera a que aparezca un texto traducido clave (header tab del banner) - más fiable que isInitialized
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
> 51  |     await expect(page.locator('text=Nv.')).toBeVisible({ timeout: 10000 });
      |                                            ^ Error: expect(locator).toBeVisible() failed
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
  106 |     await page.locator('role=banner >> button:has-text("ES")').click();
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