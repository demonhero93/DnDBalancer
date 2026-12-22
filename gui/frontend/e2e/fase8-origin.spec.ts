import { test, expect } from '@playwright/test';

async function waitForHydration(page) {
  await page.waitForSelector('role=banner >> text=Encuentro', { timeout: 90000 });
  await page.waitForFunction(() => window.__I18N__?.isInitialized === true, { timeout: 10000 });
  await page.waitForTimeout(500);
}

async function clickAddAndWaitFor(page) {
  const [response] = await Promise.all([
    page.waitForResponse('/api/party/generate'),
    page.locator('.party-add-btn').click(),
  ]);
  return await response.json();
}

async function openEdit(page) {
  await page.getByRole('button', { name: 'Aleatorio', exact: true }).click();
  await clickAddAndWaitFor(page);
  await page.getByRole('button', { name: 'Editar' }).click();
  return page.locator('.character-card-edit').first();
}

test.describe('Fase 8 - Raza y trasfondo contra la API D&D 2024', () => {
  test.beforeEach(async ({ page }) => {
    await page.addInitScript(() => {
      localStorage.setItem('i18nextLng', 'es');
    });
    await page.goto('/');
    await page.waitForLoadState('networkidle');
    await waitForHydration(page);
  });

  test('Raza válida: chips de raza se actualizan en vivo, sin rojo', async ({ page }) => {
    await page.route('**/api/catalog/origin*', (route) =>
      route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify({ status: 'found', traits: ['Resourceful', 'Skillful'] }),
      }),
    );

    const card = await openEdit(page);
    const raceInput = card.locator('input[aria-label="Raza"]');
    await raceInput.fill('Humano');
    await raceInput.blur();

    await expect(card.locator('.character-card-trait', { hasText: 'Resourceful' })).toBeVisible({ timeout: 5000 });
    await expect(card.locator('.character-card-origin-error')).toHaveCount(0);
    await expect(raceInput).not.toHaveClass(/character-card-origin-input-error/);
  });

  test('Raza inventada: campo en rojo con aviso, no bloquea guardar', async ({ page }) => {
    await page.route('**/api/catalog/origin*', (route) =>
      route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify({ status: 'not_found', traits: [] }),
      }),
    );

    const card = await openEdit(page);
    const raceInput = card.locator('input[aria-label="Raza"]');
    await raceInput.fill('Gnomo Volador');
    await raceInput.blur();

    const error = card.locator('.character-card-origin-error');
    await expect(error).toBeVisible({ timeout: 5000 });
    await expect(error).toContainText('No encontrada en la API D&D 2024');
    await expect(raceInput).toHaveClass(/character-card-origin-input-error/);
    await expect(page.getByRole('button', { name: 'Guardar cambios' })).toBeEnabled();
  });

  test('API caída: sin rojo y no bloquea guardar', async ({ page }) => {
    await page.route('**/api/catalog/origin*', (route) => route.abort('failed'));

    const card = await openEdit(page);
    const raceInput = card.locator('input[aria-label="Raza"]');
    await raceInput.fill('Humano');
    await raceInput.blur();
    await page.waitForTimeout(800);

    await expect(card.locator('.character-card-origin-error')).toHaveCount(0);
    await expect(raceInput).not.toHaveClass(/character-card-origin-input-error/);
    await expect(page.getByRole('button', { name: 'Guardar cambios' })).toBeEnabled();
  });

  test('Campo vacío: quita los rasgos de ese origen sin aviso', async ({ page }) => {
    const generated = await (async () => {
      await page.getByRole('button', { name: 'Aleatorio', exact: true }).click();
      return clickAddAndWaitFor(page);
    })();
    const raceTraits = (generated.members[0].traits || []).filter((t) => t.source === 'race');
    test.skip(raceTraits.length === 0, 'el template generado no tiene rasgos de raza');

    await page.getByRole('button', { name: 'Editar' }).click();
    const card = page.locator('.character-card-edit').first();
    const raceInput = card.locator('input[aria-label="Raza"]');
    await raceInput.fill('');
    await raceInput.blur();
    await page.waitForTimeout(800);

    await expect(card.locator('.character-card-origin-error')).toHaveCount(0);
    await expect(card.locator('.character-card-trait', { hasText: raceTraits[0].name })).toHaveCount(0);
  });
});
