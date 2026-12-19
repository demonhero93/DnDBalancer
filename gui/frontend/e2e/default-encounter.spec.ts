import { test, expect } from '@playwright/test';

// Helper: espera a que la app hidrate (i18n inicializado + textos traducidos)
async function waitForHydration(page) {
  // Espera a que aparezca un texto traducido clave (header tab del banner) - más fiable que isInitialized
  await page.waitForSelector('role=banner >> text=Encuentro', { timeout: 90000 });
  // Verificación adicional: i18n inicializado
  await page.waitForFunction(() => window.__I18N__?.isInitialized === true, { timeout: 10000 });
  // Pequeña pausa extra para asegurar hidratación completa
  await page.waitForTimeout(500);
}

test.describe('Default Encounter E2E', () => {
  test.beforeEach(async ({ page }) => {
    // Pre-setea locale en localStorage para evitar detección navigator (race condition)
    await page.addInitScript(() => {
      localStorage.setItem('i18nextLng', 'es');
    });
    await page.goto('/');
    await page.waitForLoadState('networkidle');
    await waitForHydration(page);
  });

  test('loads encounter screen with default empty state', async ({ page }) => {
    // Check banner header tabs (únicos en banner)
    await expect(page.locator('role=banner >> text=Encuentro')).toBeVisible();
    await expect(page.locator('role=banner >> text=Resultados')).toBeVisible();
    
    // Check Party zone - empty state
    await expect(page.locator('text=GRUPO')).toBeVisible();
    await expect(page.locator('text=Sin personajes. Pulsa "{add}" para añadir.')).toBeVisible();
    
    // Check Enemies zone - catálogo carga automáticamente, verificar que hay monstruos
    await expect(page.locator('text=ENEMIGOS (0/20)')).toBeVisible();
    // El catálogo carga automáticamente, verificar que hay monstruos en la lista
    await expect(page.locator('text=Adult Red Dragon')).toBeVisible({ timeout: 10000 });
    
    // Check Simulation zone
    await expect(page.locator('text=SIMULACIÓN')).toBeVisible();
    await expect(page.locator('input[type="range"][max="100000"]')).toBeVisible();
  });

  test('generates random party via API', async ({ page }) => {
    // Click generate party button en PartyZone (botón "+ PJ" único en zona partido)
    await page.locator('section[aria-labelledby="party-title"] >> button:has-text("+ PJ")').click();
    
    // Wait for party to be generated (API call)
    await page.waitForResponse('/api/party/generate');
    
    // Check that party members appear (multiple members have "Nv." in their summary)
    await expect(page.locator('text=Nv.').first()).toBeVisible({ timeout: 10000 });
    await expect(page.locator('text=HP').first()).toBeVisible();
    await expect(page.locator('text=CA').first()).toBeVisible();
  });

  test('searches and adds monsters', async ({ page }) => {
    // Search for goblin
    await page.fill('input[placeholder="Buscar monstruo..."]', 'goblin');
    await page.waitForResponse(/catalog\/monsters/);
    
    // Wait for results
    await expect(page.locator('text=Goblin').first()).toBeVisible({ timeout: 10000 });
    
    // Click to add first goblin
    await page.locator('button:has-text("Goblin")').first().click();
    
    // Check enemy appears in selected list (en zona ENEMIGOS)
    await expect(page.locator('section[aria-labelledby="enemies-title"] >> text=Goblin').first()).toBeVisible({ timeout: 5000 });
  });

  test('runs simulation with default encounter', async ({ page }) => {
    test.setTimeout(60000);
    // First generate a party
    await page.locator('section[aria-labelledby="party-title"] >> button:has-text("+ PJ")').click();
    await page.waitForResponse('/api/party/generate');
    await page.waitForTimeout(1000);
    
    // Add some enemies
    await page.fill('input[placeholder="Buscar monstruo..."]', 'goblin');
    await page.waitForResponse(/catalog\/monsters/);
    await page.waitForTimeout(500);
    
    // Add 3 goblins
    const goblinButton = page.locator('button:has-text("Goblin")').first();
    await goblinButton.click();
    await page.waitForTimeout(500);
    await goblinButton.click();
    await page.waitForTimeout(500);
    await goblinButton.click();
    await page.waitForTimeout(500);
    
    // Check SIMULAR button is enabled in SimulationZone
    await expect(page.locator('section[aria-labelledby="simulation-title"] >> button:has-text("SIMULAR")')).toBeEnabled();
    
    // Start simulation - click SimulationZone SIMULAR button
    await page.locator('section[aria-labelledby="simulation-title"] >> button:has-text("SIMULAR")').click();
    
    // Wait for simulation to start (SSE connection)
    await page.waitForResponse('/api/simulate');
    
    // Wait a bit for React state to update and DOM to render
    await page.waitForTimeout(1000);
    
    // Wait for polling to show progress or completion
    await expect(page.locator('text=Ejecutando...').or(page.locator('text=running')).or(page.locator('text=En curso'))).toBeVisible({ timeout: 30000 });
  });

  test('switches language to EN', async ({ page }) => {
    // Click language selector - use the ES button in EncounterPage header (not App header)
    // The EncounterPage header is the second header (after App header)
    await page.locator('header').nth(1).locator('button:has-text("ES")').click();
    await page.locator('header').nth(1).locator('text=EN').click();
    
    // Esperar a que cambie el idioma (textos en inglés)
    await page.waitForSelector('text=PARTY', { timeout: 10000 });
    
    await expect(page.locator('text=PARTY')).toBeVisible();
    await expect(page.locator('text=ENEMIES')).toBeVisible();
    await expect(page.locator('text=SIMULATION')).toBeVisible();
  });

  test('switches theme', async ({ page }) => {
    // Get initial theme
    const initialBg = await page.locator('body').evaluate(el => getComputedStyle(el).backgroundColor);
    
    // Click theme toggle (should be a button with sun/moon icon)
    await page.click('button[aria-label*="tema" i], button[aria-label*="theme" i]');
    
    // Wait for theme change
    await page.waitForTimeout(500);
    
    const newBg = await page.locator('body').evaluate(el => getComputedStyle(el).backgroundColor);
    
    // Background should change (different color)
    expect(newBg).not.toBe(initialBg);
  });
});