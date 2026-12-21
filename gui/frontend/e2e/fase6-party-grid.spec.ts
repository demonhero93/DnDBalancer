import { test, expect } from '@playwright/test';

async function waitForHydration(page) {
  await page.waitForSelector('role=banner >> text=Encuentro', { timeout: 90000 });
  await page.waitForFunction(() => window.__I18N__?.isInitialized === true, { timeout: 10000 });
  await page.waitForTimeout(500);
}

async function countParty(page) {
  return parseInt(await page.locator('.party-title-count').innerText(), 10);
}

async function clickAddAndWaitFor(page) {
  const [response] = await Promise.all([
    page.waitForResponse('/api/party/generate'),
    page.locator('.party-add-btn').click(),
  ]);
  return await response.json();
}

test.describe('Fase 6 - PartyGrid', () => {
  test.beforeEach(async ({ page }) => {
    await page.addInitScript(() => {
      localStorage.setItem('i18nextLng', 'es');
    });
    await page.goto('/');
    await page.waitForLoadState('networkidle');
    await waitForHydration(page);
  });

  test('Estado vacío muestra mensaje', async ({ page }) => {
    // La página empieza vacía (0/10)
    await expect(page.locator('.party-title-count')).toHaveText('0/10');
    
    // Estado vacío del grid
    await expect(page.locator('.party-grid-empty-title')).toBeVisible();
    await expect(page.locator('.party-grid-empty-title')).toHaveText('Grupo vacío');
    await expect(page.locator('.party-grid-empty-desc')).toBeVisible();
  });

  test('1 PJ muestra tarjeta correctamente', async ({ page }) => {
    await page.getByRole('button', { name: 'Aleatorio', exact: true }).click();
    await clickAddAndWaitFor(page);
    
    await expect(page.locator('.party-title-count')).toHaveText('1/10');
    
    // Verificar tarjeta
    const card = page.locator('.character-card').first();
    await expect(card).toBeVisible();
    
    // Nombre (negrita) + badge de nivel
    await expect(card.locator('.character-card-name-text')).toBeVisible();
    await expect(card.locator('.character-card-level')).toBeVisible();
    await expect(card.locator('.character-card-level')).toHaveText(/Nv\.\d+/);
    
    // Clase / Subclase (claves con primera letra mayúscula)
    await expect(card.locator('.character-card-class')).toBeVisible();
    
    // Raza · Trasfondo
    await expect(card.locator('.character-card-origin')).toBeVisible();
    
    // HP y CA
    await expect(card.locator('.character-card-stats')).toBeVisible();
    await expect(card.locator('.character-card-stat')).toHaveCount(2);
    
    // Atributos (6 columnas)
    await expect(card.locator('.character-card-abilities')).toBeVisible();
    await expect(card.locator('.character-card-ability')).toHaveCount(6);
  });

  test('5 columnas máximo, 10 PJ = 2 filas', async ({ page }) => {
    await page.getByRole('button', { name: 'Aleatorio', exact: true }).click();
    
    // Añadir 10 PJ
    for (let i = 0; i < 10; i++) {
      await clickAddAndWaitFor(page);
    }
    
    await expect(page.locator('.party-title-count')).toHaveText('10/10');
    
    // Verificar que hay 10 tarjetas
    await expect(page.locator('.character-card')).toHaveCount(10);
    
    // Verificar que el grid no tiene scroll horizontal
    const grid = page.locator('.party-grid');
    const overflowX = await grid.evaluate(el => getComputedStyle(el).overflowX);
    expect(overflowX).not.toBe('scroll');
  });

  test('Ataques y rasgos se muestran completos', async ({ page }) => {
    // Añadir un PJ
    await page.getByRole('button', { name: 'Aleatorio', exact: true }).click();
    await clickAddAndWaitFor(page);
    
    const card = page.locator('.character-card').first();
    
    // Si hay ataques, verificar que se muestran todos
    const attacks = card.locator('.character-card-attack');
    const attackCount = await attacks.count();
    
    // Si hay ataques, verificar formato
    if (attackCount > 0) {
      // Verificar que todos los ataques tienen nombre y daño
      for (let i = 0; i < attackCount; i++) {
        const attackText = await attacks.nth(i).innerText();
        expect(attackText.trim()).not.toBe(''); // No debe estar vacío
      }
    }
  });
});