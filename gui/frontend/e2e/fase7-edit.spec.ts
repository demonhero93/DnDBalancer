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

test.describe('Fase 7 - Modo edición de tarjetas', () => {
  test.beforeEach(async ({ page }) => {
    await page.addInitScript(() => {
      localStorage.setItem('i18nextLng', 'es');
    });
    await page.goto('/');
    await page.waitForLoadState('networkidle');
    await waitForHydration(page);
  });

  test('Modo lectura: tarjetas sin botones de editar', async ({ page }) => {
    await page.getByRole('button', { name: 'Aleatorio', exact: true }).click();
    await clickAddAndWaitFor(page);
    
    const card = page.locator('.character-card').first();
    // En modo lectura no debe haber inputs
    await expect(card.locator('input')).toHaveCount(0);
    // No debe haber botón de papelera
    await expect(card.locator('button')).toHaveCount(0);
  });

  test('Modo edición: tarjetas tienen inputs y papelera', async ({ page }) => {
    await page.getByRole('button', { name: 'Aleatorio', exact: true }).click();
    await clickAddAndWaitFor(page);
    
    await page.getByRole('button', { name: 'Editar' }).click();
    
    const card = page.locator('.character-card-edit').first();
    await expect(card).toBeVisible();
    // Debe haber input de nombre
    const inputCount = await card.locator('input').count();
    expect(inputCount).toBeGreaterThan(0);
    // Debe haber botón de papelera
    await expect(card.locator('button[aria-label="Eliminar"]')).toBeVisible();
    
    // Cancelar sale del modo edición
    await page.getByRole('button', { name: 'Cancelar', exact: true }).click();
    await expect(card.locator('input')).toHaveCount(0);
  });

  test('Validación: nombre vacío deshabilita guardar', async ({ page }) => {
    await page.getByRole('button', { name: 'Aleatorio', exact: true }).click();
    await clickAddAndWaitFor(page);
    
    await page.getByRole('button', { name: 'Editar' }).click();
    
    const card = page.locator('.character-card-edit').first();
    const nameInput = card.locator('input').first();
    
    await nameInput.click();
    await nameInput.fill('');
    
    // El botón Guardar cambios debe estar deshabilitado
    const saveBtn = page.getByRole('button', { name: 'Guardar cambios' });
    await expect(saveBtn).toBeDisabled();
  });

  test('Añadir y quitar ataque', async ({ page }) => {
    await page.getByRole('button', { name: 'Aleatorio', exact: true }).click();
    await clickAddAndWaitFor(page);
    
    await page.getByRole('button', { name: 'Editar' }).click();
    
    const card = page.locator('.character-card-edit').first();
    
    // Botón añadir ataque
    await card.getByText('+ Añadir ataque').click();
    
    // Debe aparecer una nueva fila de ataque
    const attackCount = await card.locator('.character-card-attack-row').count();
    expect(attackCount).toBeGreaterThan(0);
    
    // Quitar ataque
    const removeButtons = card.locator('button[aria-label="Eliminar"]');
    const count = await removeButtons.count();
    if (count > 1) {
      await removeButtons.nth(1).click(); // Quitar el segundo (el recién añadido)
    }
  });
});