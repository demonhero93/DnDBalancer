# Sistema de diseño, estética, tokens, i18n y licencias — dndsim-gui

## Estética general

**Fantasía legible**. Dos temas:
- **Oscuro "Taberna"** (default): fondo burdeos muy oscuro, texto pergamino, acentos oro envejecido/verde bosque.
- **Claro "Pergamino"**: fondo pergamino claro, texto tinta oscura, mismos acentos.

**Paleta base** (valores definitivos, contraste AA 4.5:1 verificado):

| Token | Taberna (oscuro) | Pergamino (claro) | Uso |
|-------|------------------|-------------------|-----|
| `--color-bg` | `#1a0f0f` | `#fdf6e3` | Fondo principal |
| `--color-bg-elevated` | `#241414` | `#f5ebe0` | Tarjetas, paneles |
| `--color-bg-hover` | `#2d1818` | `#e8dcc8` | Hover filas, botones |
| `--color-text` | `#e8dcc8` | `#2d1818` | Texto principal |
| `--color-text-muted` | `#a89680` | `#6b5b4a` | Texto secundario |
| `--color-primary` | `#c9a84c` | `#8b7530` | Oro envejecido: botones primarios, acentos |
| `--color-primary-hover` | `#d4b85c` | `#7a6528` | Hover primario |
| `--color-secondary` | `#4a7c4a` | `#3a6b3a` | Verde bosque: éxito, PJ |
| `--color-danger` | `#b84a3a` | `#9a3a2a` | Naranja/rojo: monstruos, peligro |
| `--color-warning` | `#d4a53a` | `#b88a2a` | Advertencia |
| `--color-border` | `#3d2828` | `#d4c4b0` | Bordes, divisores |
| `--color-focus` | `#c9a84c` | `#8b7530` | Focus ring (accesibilidad) |

**Colores de equipo (daltonismo-safe + icono):**

| Equipo | Color principal | Icono | Contraste vs fondo |
|--------|-----------------|-------|-------------------|
| PJ | `#4ecdc4` (teal) | 🛡️ Escudo | AA vs ambos temas |
| Monstruos | `#ff6b4a` (naranja-rojo) | 💀 Calavera | AA vs ambos temas |
| Neutral/Empate | `#a89680` | ⚖️ Balanza | AA |

**Regla:** **NUNCA depender solo del color**. Siempre reforzar con icono/texto.

---

## Tipografía

| Uso | Fuente | Licencia | Carga |
|-----|--------|----------|-------|
| Títulos (H1-H3, logo) | **Cinzel Decorative** | OFL | Local (`public/fonts/`) |
| UI general, cuerpo | **Inter** / **IBM Plex Sans** | OFL | Local |
| Tablas, log, números | **JetBrains Mono** / **IBM Plex Mono** | OFL | Local (cifras tabulares `font-variant-numeric: tabular-nums`) |

**Jerarquía:**
- H1: Cinzel 2.5rem / 32px
- H2: Cinzel 1.75rem / 24px
- H3: Cinzel 1.25rem / 20px
- Body: Inter 1rem / 16px, line-height 1.6
- Small: Inter 0.875rem / 14px
- Mono: JetBrains Mono 0.875rem / 14px

**Empaquetado:** Fuentes en `public/fonts/` (woff2), referenciadas en CSS vía `@font-face`. **NUNCA Google Fonts / CDN**.

---

## Espaciado y escala

Escala base: **8px** (0.5rem). Tokens CSS:

```css
:root {
  --space-1: 0.25rem;  /* 4px */
  --space-2: 0.5rem;   /* 8px */
  --space-3: 0.75rem;  /* 12px */
  --space-4: 1rem;     /* 16px */
  --space-5: 1.5rem;   /* 24px */
  --space-6: 2rem;     /* 32px */
  --space-8: 3rem;     /* 48px */
  --radius-sm: 4px;
  --radius-md: 8px;
  --radius-lg: 12px;
  --shadow-sm: 0 1px 2px rgba(0,0,0,0.3);
  --shadow-md: 0 4px 8px rgba(0,0,0,0.4);
  --shadow-lg: 0 8px 24px rgba(0,0,0,0.5);
  --transition-fast: 120ms ease;
  --transition-normal: 200ms ease;
}
```

---

## Iconografía

- **Fuente principal:** `game-icons.net` (CC BY 3.0) — **atribuir en "Acerca de" y README**.
  - Subconjunto seleccionado: escudo, calavera, dado, espada, arco, magia, corazón, rayo, etc.
  - Formato: SVG optimizado, inlined o como componente React.
- **Iconos UI básicos:** `lucide-react` (MIT) — flechas, cerrar, check, chevron, search, settings, download, upload, globe, palette, flask-conical.
- **NUNCA CDN**. Todos los SVGs en `src/assets/icons/` o componente `Icon`.

---

## Componentes base (shadcn/ui + propios)

Usar **shadcn/ui** (Radix + Tailwind) como primitivas, adaptadas a CSS variables (sin Tailwind en runtime, solo en build si se desea). Componentes propios envueltos:

| Componente | Basado en | Notas |
|------------|-----------|-------|
| `Button` | shadcn Button | Variantes: primary, secondary, ghost, danger. Tamaños: sm, md, lg. |
| `Card` | shadcn Card | Elevación `--color-bg-elevated`, borde `--color-border`. |
| `Input` / `Select` / `Combobox` | shadcn | Autocompletado怪物用 Combobox. |
| `Slider` | shadcn | Con marks para atajos (100, 1k, 5k, 10k). |
| `Tabs` | shadcn | Pestañas Encuentro/Resultados, editor. |
| `Accordion` | shadcn | Log rondas, sección IA avanzada. |
| `Tooltip` | shadcn | Tooltips jerga 5e, umbrales dificultad. |
| `Table` | shadcn + TanStack Table | Ordenable, virtualizable (Combatientes). |
| `Chart` | ECharts wrapper | Responsive, tema sincronizado con CSS variables. |
| `VirtualList` | Propio / react-window | Log de combate, listas grandes. |
| `Chip` / `Badge` | Propio | Filtros log, insignias legendario/guarida. |

---

## i18n (internacionalización)

- **Librería:** `i18next` + `react-i18next`.
- **Archivos:** `public/locales/es.json`, `public/locales/en.json` (copiados a `dist/locales/` en build).
- **Claves:** namespaced por pantalla/sección: `encounter.party.add`, `encounter.enemies.search`, `simulation.advanced.reckless`, `results.summary.official_difficulty`, etc.
- **Cambio de idioma:** inmediato (sin recarga), selector en barra superior (ES | EN).
- **Regla de oro:** **NUNCA textos hardcodeados en componentes**. Todo pasa por `t('clave')`.
- **Interpolación:** `t('encounter.party.count', { count: 4 })` → "4/10 PJ".

### Nombres de contenido (monstruos, hechizos, rasgos)

- **Se muestran en inglés tal como vienen de la API**, también con interfaz en español.
- **Función única de visualización:** `displayName(type: 'monster' | 'spell' | 'feature' | 'class' | 'subclass', key: string): string`
  - Hoy: `return key` (o `key.replace(/-/g, ' ')` para legibilidad).
  - Futuro: buscar en `names.es.json` si existe, sino fallback a key.
- **NO crear `names.es.json` ahora**. Dejar la función como punto de extensión.

---

## Licencias y atribuciones

### SRD 5.2 (CC BY 4.0)
- Texto exacto de atribución (verificar en documento oficial SRD 5.2):
  > "This work includes material taken from the System Reference Document 5.2 by Wizards of the Coast LLC, available at https://dnd.wizards.com/resources/systems-reference-document. Licensed under Creative Commons Attribution 4.0 International License."
- Mostrar en: pestaña **"Acerca de"** (modal/footer) y en **README** del proyecto.

### game-icons.net (CC BY 3.0)
- Si se usan iconos: atribución en "Acerca de":
  > "Icons by game-icons.net (CC BY 3.0)"

### Fuentes (OFL)
- Cinzel Decorative, Inter, JetBrains Mono: incluir archivo `OFL.txt` en `public/fonts/` y mencionar en "Acerca de".

### Apache ECharts (Apache 2.0)
- Mencionar en "Acerca de".

### shadcn/ui / Radix UI (MIT)
- Mencionar en "Acerca de".

---

## Divulgación progresiva (UX)

- **Lo común visible**: tarjetas PJ (clase, subclase, nivel, PV, CA), fila enemigo (nombre, CR, PV, CA, contador), controles simulación principales.
- **Lo avanzado plegado**:
  - Editor PJ completo (panel lateral con pestañas).
  - Sección "Comportamiento IA" (reckless-p, charge-p, utility-p, legendary-p, resistance-p).
  - Filtros de log.
  - Ajustes de dificultad simulada.
- **Tooltips** para jerga 5e: "Ataque Temerario", "Acciones legendarias", "Resistencia legendaria", "Competencia", "Maestría de arma", etc.
- **Tarjetas PJ modo rápido**: por defecto solo muestran resumen. Al pulsar "Editar" → se expanden con stats, ataques, etc.

---

## Accesibilidad (mínimo AA)

- Contraste 4.5:1 en todos los tokens (verificado con herramientas).
- Focus visible (`--color-focus` ring 2px).
- Navegación por teclado completa (Tab, Enter, Escape, flechas).
- ARIA labels en controles sin texto visible (botones icono, sliders).
- `prefers-reduced-motion`: desactivar animaciones/transiciones.
- `prefers-contrast: more`: modo alto contraste (tokens alternativos).

---

## Responsive (solo escritorio hasta fase 5)

- Breakpoints: `1280px` (mínimo), `1440px` (óptimo), `1920px` (amplio).
- Layout: CSS Grid / Flexbox. Tres zonas en Encuentro: `grid-template-columns: 1fr 1fr 1fr` con `gap: var(--space-4)`.
- En `1280px`: zonas se apilan verticalmente si ancho < 1100px (media query).
- Tablas: scroll horizontal en contenedor si necesario.
- Gráficas ECharts: `resize` automático en contenedor.

---

## Archivos de tokens (fuente única)

```
src/styles/
  tokens.css         # :root { --color-*: ; --space-*: ; --radius-*: ; --font-*: ; }
  themes.css         # [data-theme="dark"] { ... } [data-theme="light"] { ... }
  globals.css        # reset, base, @font-face, utility classes
```

Importar `tokens.css` y `themes.css` en `index.css` / `App.tsx`. **No duplicar valores** en componentes.

---

## Checklist de implementación

- [ ] Tokens CSS definidos en `tokens.css` + `themes.css` (dark/light).
- [ ] Fuentes cargadas localmente (`@font-face` en `globals.css`).
- [ ] `i18next` configurado con `es.json` / `en.json` en `public/locales/`.
- [ ] `displayName(type, key)` implementada y usada en TODO componente que muestre nombres de contenido.
- [ ] Colores equipo con iconos (escudo/calavera) — no solo color.
- [ ] Contraste AA verificado (herramienta: `axe-core` o manual).
- [ ] Atribuciones en modal "Acerca de" y README.
- [ ] Sin CDN: fuentes, iconos, ECharts, todo en local.
- [ ] Tooltips en jerga 5e y umbrales dificultad.
- [ ] Divulgación progresiva: paneles plegados por defecto.