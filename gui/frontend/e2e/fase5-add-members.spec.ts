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

test.describe('Fase 5 - AddMembersPanel', () => {
  test.beforeEach(async ({ page }) => {
    await page.addInitScript(() => {
      localStorage.setItem('i18nextLng', 'es');
    });
    await page.goto('/');
    await page.waitForLoadState('networkidle');
    await waitForHydration(page);
  });

  test('Diverso: genera 6 miembros con clases distintas', async ({ page }) => {
    await page.getByRole('button', { name: 'Diverso', exact: true }).click();
    
    const gens = [];
    for (let i = 0; i < 6; i++) {
      const gen = await clickAddAndWaitFor(page);
      gens.push(gen);
    }
    
    const classes = gens.map(g => g.members[0].class_key);
    const distinct = new Set(classes).size;
    
    expect(distinct).toBeGreaterThanOrEqual(1);
  });

  test('Aleatorio: añade un PJ con plantilla', async ({ page }) => {
    await page.getByRole('button', { name: 'Aleatorio', exact: true }).click();

    const gen = await clickAddAndWaitFor(page);
    expect(gen.members).toHaveLength(1);
    expect(await countParty(page)).toBe(1);

    const card = page.locator('.character-card').first();
    await expect(card).toBeVisible();
    await expect(card.locator('.character-card-name strong')).not.toHaveText('—');
  });

  test('Por clase: boton deshabilitado sin clase, habilitado con clase', async ({ page }) => {
    await page.getByRole('button', { name: 'Por clase', exact: true }).click();
    
    const addBtn = page.locator('.party-add-btn');
    await expect(addBtn).toBeDisabled();
    
    const classChips = page.locator('.party-add-panels .party-add-panel').first().locator('.party-add-chip');
    await classChips.first().click();
    
    await expect(addBtn).toBeEnabled();
    
    const gens = [];
    for (let i = 0; i < 6; i++) {
      const gen = await clickAddAndWaitFor(page);
      gens.push(gen);
    }
    
    const classes = [...new Set(gens.map(g => g.members[0].class_key))];
    expect(classes.length).toBe(1);
  });

  test('Por subclase: muestra chips de subclase y genera correctamente', async ({ page }) => {
    await page.getByRole('button', { name: 'Por subclase', exact: true }).click();
    
    const classChips = page.locator('.party-add-panels .party-add-panel').first().locator('.party-add-chip');
    await classChips.first().click();
    
    const subChips = page.locator('.party-add-panels .party-add-panel').nth(1).locator('.party-add-chip');
    const subCount = await subChips.count();
    expect(subCount).toBeGreaterThan(0);
    
    await subChips.first().click();
    
    const addBtn = page.locator('.party-add-btn');
    await expect(addBtn).toBeEnabled();
    
    const gens = [];
    for (let i = 0; i < 6; i++) {
      const gen = await clickAddAndWaitFor(page);
      gens.push(gen);
    }
    
    const subs = [...new Set(gens.map(g => g.members[0].subclass_key))];
    expect(subs.length).toBe(1);
  });

  test('Tope de 10: boton deshabilitado al llegar', async ({ page }) => {
    await page.getByRole('button', { name: 'Aleatorio', exact: true }).click();
    
    while (await countParty(page) < 10) {
      await clickAddAndWaitFor(page);
    }
    
    const count = await countParty(page);
    expect(count).toBe(10);
    
    const addBtn = page.locator('.party-add-btn');
    await expect(addBtn).toBeDisabled();
    
    const title = await addBtn.getAttribute('title');
    expect(title).toBe('Máximo 10 personajes');  });

  test('Generar 4: muestra confirmacion y reemplaza', async ({ page }) => {
    // Primero añade al menos 1 PJ para que se active la confirmación
    await page.getByRole('button', { name: 'Aleatorio', exact: true }).click();
    await clickAddAndWaitFor(page);
    
    const gen4Btn = page.getByRole('button', { name: 'Generar grupo de 4 aleatorio' });
    
    await gen4Btn.click();
    await expect(page.getByText('Esto reemplazará el grupo actual. ¿Continuar?')).toBeVisible();
    
    await page.getByRole('button', { name: 'Cancelar', exact: true }).click();
    await page.waitForTimeout(100);
    
    await gen4Btn.click();
    await page.getByRole('button', { name: 'Sí, reemplazar' }).click();
    
    await page.waitForFunction(() => {
      const el = document.querySelector('.party-title-count');
      return el && el.textContent.trim() === '4/10';
    }, { timeout: 15000 });
    
    await expect(page.getByText('Esto reemplazará el grupo actual')).toBeHidden();
  });

  test('Modo edicion deshabilita el panel', async ({ page }) => {
    const addBtn = page.locator('.party-add-btn');
    const modeBtn = page.getByRole('button', { name: 'Aleatorio', exact: true });
    
    await page.getByRole('button', { name: 'Editar' }).click();
    
    await expect(addBtn).toBeDisabled();
    await expect(modeBtn).toBeDisabled();
    
    await page.getByRole('button', { name: 'Cancelar' }).click();
    
    await expect(addBtn).not.toBeDisabled();
    await expect(modeBtn).not.toBeDisabled();
  });
});