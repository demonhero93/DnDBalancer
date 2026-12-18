# Bucle de verificación visual — dndsim-gui

## Regla fundamental

**Tras CADA cambio visual** (componente, estilo, layout, texto, gráfico, interacción):
1. **Levanta la app** (backend + frontend).
2. **Captura pantalla** de los estados afectados.
3. **Revisa la consola** del navegador (errores, warnings, network failures).
4. **Solo entonces** da la tarea por terminada.

Herramientas: **Playwright MCP** (preferido) o **Chrome DevTools MCP**. Capturas **NO se versionan** (guardar en `browser/` o temp).

---

## Matriz mínima de verificación

| Dimensión | Valores a probar |
|-----------|------------------|
| **Viewport** | 1440×900 (óptimo), 1280×720 (mínimo) |
| **Tema** | Oscuro "Taberna" (default), Claro "Pergamino" |
| **Idioma** | ES, EN (verificar desbordes con textos largos en EN) |
| **Estados Grupo** | 0 PJ, 1 PJ, 5 PJ, 10 PJ (límite) |
| **Estados Enemigos** | 0, 1, 5, 10, 20 (límite) |
| **Resultados** | n=10, n=1000, n=10000 (log virtualizado, histogramas) |
| **Red** | Online (primera carga), Offline (caché descargada, sin red) |
| **Consola** | 0 errores JS, 0 warnings React, 0 network failures (excepto 404 esperados) |

**Ejecutar TODOS los combos relevantes** tras cambios que toquen layout, temas, i18n, datos.

---

## Checklist por tipo de cambio

### Cambio en componente UI (botón, input, tarjeta, tabla, gráfico)
- [ ] Render correcto en 1440px y 1280px
- [ ] Tema oscuro y claro: colores, bordes, sombras, texto legible
- [ ] ES y EN: textos no se desbordan, truncación/ellipsis si procede
- [ ] Estados: default, hover, focus, disabled, loading, error
- [ ] Teclado: Tab navega, Enter/Space activa, Escape cierra modales
- [ ] Screen reader: ARIA labels, roles correctos
- [ ] Consola: sin errores/warnings nuevos

### Cambio en layout / CSS / tokens
- [ ] Tres zonas Encuentro: anchos correctos, gap consistente
- [ ] Breakpoint 1100px: apilamiento vertical correcto
- [ ] No overflow horizontal en viewport mínimo
- [ ] Tokens CSS variables usados (no valores hardcodeados)
- [ ] Transiciones suaves (`--transition-normal`)
- [ ] `prefers-reduced-motion`: sin animaciones
- [ ] `prefers-contrast: more`: modo alto contraste funcional

### Cambio en i18n / textos
- [ ] Clave nueva en `es.json` Y `en.json`
- [ ] Cambio idioma inmediato (sin recarga)
- [ ] Textos largos EN: no rompen layout (botones, tooltips, tabs)
- [ ] Interpolación correcta: `t('key', { count: 5 })`

### Cambio en simulación / backend
- [ ] Endpoint `/api/simulate` devuelve SSE: `progress`, `done`, `error`
- [ ] Cancelar funciona (termina worker, limpia estado)
- [ ] Resultados agregados correctos (suman 100%)
- [ ] Log primer combate completo si `show_first_combat=true`
- [ ] Semilla: misma config + misma seed = mismos resultados
- [ ] Pool de procesos: no bloquea event loop (verificar con n=10000)
- [ ] Tiempo estimado razonable (heurística simple)

### Cambio en guardado/carga JSON
- [ ] "Guardar encuentro" → descarga .json válido (schema v1)
- [ ] "Guardar resultados" → actualiza `results` en encuentro
- [ ] Cargar .json → valida, migra si schema antiguo, errores claros
- [ ] Aviso al cerrar con cambios sin guardar (`beforeunload`)
- [ ] Modo aleatorio/diverso: miembros resueltos guardados → reproducible

### Cambio en dificultad (oficial / simulada)
- [ ] Oficial: cálculo coincide con `xp_budget.json` (test: niv5×4 + troll+3gob+gobboss = Moderada)
- [ ] Simulada: umbrales de `difficulty_thresholds.json` respetados
- [ ] Ambos medidores visibles juntos en Resultados > Resumen
- [ ] Tooltip en simulada: "estimación... no sustituye tabla oficial"
- [ ] Ajustes: editar umbrales → persiste en `difficulty_thresholds.json`

### Cambio en offline / caché
- [ ] Primera ejecución: asistente "Descargar catálogo" con progreso
- [ ] Insignia "Offline ✓" tras descarga completa
- [ ] Sin red + caché completa: app carga, simula, resultados OK
- [ ] Sin red + caché incompleta: descarga al vuelo si hay red, error claro si no

---

## Protocolo de captura (Playwright MCP)

```javascript
// Ejemplo flujo típico
await tools.playwright.browser_navigate({ url: "http://127.0.0.1:8765" });
await tools.playwright.browser_wait_for({ text: "DnD Sim" });

// Captura estado base
await tools.playwright.browser_screenshot({ filename: "browser/encounter-base.png" });

// Interacciones (ej. añadir PJ, cambiar tema, simular)
await tools.playwright.browser_click({ target: "button:has-text('+ PJ')" });
await tools.playwright.browser_screenshot({ filename: "browser/party-editor-open.png" });

// Verificar consola
const console = await tools.playwright.browser_console_messages({ level: "error" });
// Assert: console.errors.length === 0
```

**Guardar capturas en** `browser/` (gitignored). Nombrar: `browser/<feature>-<state>-<viewport>-<theme>-<lang>.png`.

---

## Qué informar si NO se pudo verificar

**Nunca des por verificado lo que no probaste.** En el informe final, lista explícitamente:

- "No verificado: móvil (fase 5)"
- "No verificado: escalado monstruos (fase 2)"
- "No verificado: replay visual (fase 3)"
- "No verificado: comparador A/B (fase 4)"
- "No verificado: viewport > 1920px"
- "No verificado: screen reader real (solo axe-core automatizado)"
- "Pendiente: test con n=50000 (performance)"

---

## Integración en flujo de trabajo del agente

1. **Antes de empezar**: leer `references/verification.md` completo.
2. **Durante implementación**: tras cada archivo tocado que afecte UI, ejecutar verificación relevante.
3. **Antes de cerrar tarea**: ejecutar matriz completa (o subconjunto justificado) y documentar resultados.
4. **En informe final**: incluir capturas clave, estado consola, items no verificados.

---

## Herramientas disponibles

| Herramienta | Uso | Comando MCP |
|-------------|-----|-------------|
| Playwright MCP | Navegación, clicks, screenshots, console, network | `tools.playwright.*` |
| Chrome DevTools MCP | Console, network, performance, memory, Lighthouse | `tools.chrome-devtools.*` |
| Lighthouse (via DevTools) | Performance, accessibility, SEO audit | `tools.chrome-devtools.lighthouse` |

**Preferir Playwright MCP** para flujos de interacción y capturas. Usar DevTools MCP para diagnóstico profundo (memory leaks, performance profiling).

---

## Automatización futura (fase 1+)

- Script `verify:visual` que levanta backend+frontend, ejecuta suite Playwright, genera reporte HTML en `browser/report/`.
- CI: ejecutar en PRs que toquen `gui/` (opcional, requiere display virtual).
- Baseline visual: snapshots de referencia para diff automático (fase 2+).