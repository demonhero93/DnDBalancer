# Pantalla "Grupo": ESPECIFICACIÓN + PLAN POR FASES (reconstrucción desde cero)

> Lee este documento ENTERO antes de hacer nada. Es una especificación cerrada. Si algo es ambiguo, contradictorio o falta información, **PARA y pregúntame**. No interpretes ni improvises el diseño.
> **Ignora cualquier conversación o trabajo previo sobre esta pantalla.** La pantalla antigua no es una base: se elimina (Fase 1) y la nueva se construye desde cero.

## 0. Reglas de trabajo

1. **Antes de la Fase 0 solo se crea la skill del "Paso previo".** La **Fase 0 es solo lectura.** Aparte del fichero de esa skill, no modifiques ningún fichero hasta que yo apruebe el informe de la Fase 0.
2. Trabaja **una fase cada vez**. **Al empezar cada fase, carga la skill `party-screen-spec`** con la herramienta `skill({ name: "party-screen-spec" })` y relee lo que toque. Al terminar cada fase:
   - ejecuta la **autocomprobación** de la skill (sección 6 de la skill) y pega su resultado;
   - ejecuta typecheck, lint y build (sin errores);
   - pega los **criterios de aceptación de esa fase marcados ✅/❌**, con el **formato de informe de la skill**;
   - resume en 5-10 líneas los ficheros creados, modificados o borrados;
   - **para y espera mi OK** antes de la siguiente.
   Si el repo usa git, trabaja en una rama nueva (`feat/party-redesign`) y haz un commit por fase: `feat(party): fase N – <título>`.
3. Si puedes arrancar la app y hacer capturas (Playwright u otra herramienta), compara con los dibujos de este documento. Si no puedes, dilo y **no afirmes que "se ve igual"**.
4. Convenciones del repo: React + TypeScript, Zustand (`useEncounterStore`), react-i18next, variables CSS `--color-*` y clases existentes (`btn-primary`, `btn-secondary`, `btn-ghost`…). **No añadas librerías.**
5. **Todo texto visible va por i18n** (`es.json` y `en.json`). Nada hardcodeado.
6. **Diseño fluido:** prohibido usar anchos o altos fijos en px en contenedores. Usa grid/flex, `rem`, `%`, `minmax()`, `fr`. Solo escritorio por ahora, pero debe adaptarse a cualquier ancho.
7. No toques nada fuera de la pantalla del grupo sin avisarme (simulación, resultados, otras vistas).
8. **Todo el código nuevo de la pantalla va en una carpeta nueva `components/party/`** (o la ruta equivalente del repo), con los nombres de este documento. No copies ni adaptes código de los componentes antiguos. Solo puedes consultarlos en la Fase 0 para entender contratos de datos (endpoints, forma del store).

## 1. Qué se construye (en una frase)

Una pantalla "Grupo" con **3 apartados apilados**: (1) barra de título con contador y botón Editar; (2) panel para añadir personajes con selector de modo; (3) rejilla de tarjetas de personaje (máx. 5 columnas × 2 filas = 10 PJ) que se vuelven editables todas a la vez al pulsar Editar.

Glosario: **PJ** = personaje del grupo. **Modo** = forma de añadir PJ. **Draft** = copia temporal del grupo mientras se edita.

## 2. Punto de partida

La pantalla antigua (`PartyZone`, `PartyHeader`, `MemberCardView`, `PartyMemberCard`, `BatchEditModal`, `InlineCharacterEditor`, `EditorPanel`) **se retira entera** en la Fase 1. Nada de su aspecto, textos ni comportamiento hay que conservarlo. Lo único que se mantiene es:
- el store (`encounterStore`), que se amplía en la Fase 3;
- los endpoints `/api/catalog/classes` y `/api/party/generate`, que se amplían en la Fase 2;
- los parámetros de simulación (`sim_params`), de los que se sigue leyendo `seed`, `reckless_p` y `charge_p`.

## 3. Decisiones cerradas (no se discuten)

- Clase y subclase se muestran **con su clave tal cual** (p. ej. `Rogue / Arcane_trickster`, con la primera letra de cada una en mayúscula). **No se traducen.** Los chips de clase y subclase también usan la clave.
- **Nombre y nivel iniciales vienen de los templates.** No hay generador de nombres. Los PJ nuevos conservan el nivel de su template. **El nivel solo se puede editar en modo edición (entero 1-20)** y, al cambiarlo, se recalculan **únicamente los rasgos de clase y subclase** (ver Fase 7b). HP, CA, atributos y ataques **no** se tocan automáticamente.
- Orden de las tarjetas: el de inserción en el grupo.
- Ataques: se muestran como `Daga 1d4`, uno por línea, **todos** (sin "+N más").
- Rasgos: chips pequeños con el nombre —y, si existe, el detalle escalado entre paréntesis (p. ej. `Ataque furtivo (3d6)`)—, **todos**.
- Máximo 10 PJ. Modo por defecto al abrir la pantalla: **Aleatorio**.
- **No hay modo "Manual", ni semilla visible, ni texto descriptivo del modo.**
- Referencia visual de colores (usa las variables CSS existentes del repo; estos valores son solo orientación): fondo `#1a0f10`, panel `#241617`, borde `#3d2a2a`, texto `#f1e7dd`, texto atenuado `#b8a498`, acento amarillo `#d8b455`, error `#ff8a80`. Si falta una variable de error, crea solo `--color-danger-soft` o equivalente.
- Los tres botones principales (**Editar, Añadir, Generar grupo de 4 aleatorio**) usan el **mismo amarillo** (estilo `btn-primary`).

## 4. Especificación visual

### 4.1 Estructura general (vista normal, con el modo "Por subclase" seleccionado)

```
┌──────────────────────────────────────────────────────────────────────────────┐
│ GRUPO (6/10)                                                       [ Editar ]│ ← Apartado 1 (sin borde de panel)
├──────────────────────────────────────────────────────────────────────────────┤
│ ┌─ panel con borde y fondo elevado ─────────────────────────────────────────┐│ ← Apartado 2
│ │ Modo: [Aleatorio] [Diverso] [Por clase] [Por subclase]          [Añadir]  ││   fila 1
│ │ ┌ Clase ───────────────────────────┐ ┌ Subclase de Fighter ────────────┐  ││   fila 2 (condicional)
│ │ │ [Barbarian][Bard][Cleric]...     │ │ [Champion][Battle_master]...    │  ││
│ │ └──────────────────────────────────┘ └─────────────────────────────────┘  ││
│ │ [Generar grupo de 4 aleatorio]  Clases y subclases distintas entre sí     ││   fila 3
│ └───────────────────────────────────────────────────────────────────────────┘│
│ [ PJ 1 ] [ PJ 2 ] [ PJ 3 ] [ PJ 4 ] [ PJ 5 ]                                 │ ← Apartado 3
│ [ PJ 6 ]                                                                     │
└──────────────────────────────────────────────────────────────────────────────┘
```
Separación vertical entre apartados: `1rem`. Padding de página: `1.5rem 2rem`.

### 4.2 Apartado 1: barra de título (`PartyTitleBar`)

- Izquierda: `GRUPO` (fuente display/serif del repo, mayúsculas, espaciado de letras ligero, ~1.75rem) seguido de `(n/10)` en texto atenuado y algo más pequeño. `n` = nº actual de PJ; `10` = máximo.
- Derecha: botón **Editar** (primario amarillo).
- **Estado edición:** junto al título aparece el texto atenuado "Modo edición". El botón Editar se sustituye por **Cancelar** (secundario) y **Guardar cambios** (primario). El contador sigue visible.

### 4.3 Apartado 2: panel "Añadir personajes" (`AddMembersPanel`)

Un único panel (borde `1px`, radio ~10px, padding ~1rem, columna con `gap 0.75rem`) con tres filas.

**Fila 1** (flex, `gap`, `align-items:center`, `flex-wrap`):
- Etiqueta atenuada "Modo:".
- Grupo de 4 botones segmentados, en este orden: **Aleatorio · Diverso · Por clase · Por subclase**. El activo va en amarillo relleno; los demás con borde y fondo transparente. Cada botón usa `aria-pressed`. Solo uno activo.
- Botón **Añadir** (primario), al extremo derecho (`margin-left:auto`).

**Fila 2** (solo en "Por clase" y "Por subclase"):
- *Por clase:* **un** panel "Clase" a todo el ancho.
- *Por subclase:* **dos** paneles lado a lado (grid `3fr 2fr`): "Clase" y "Subclase de {Clase}". Si aún no hay clase elegida, el segundo panel muestra el texto atenuado "Elige una clase primero" y no tiene chips.
- Cada panel: título pequeño en mayúsculas atenuado + chips (`flex-wrap`). Un chip es un botón pequeño con `aria-pressed`; el seleccionado va en amarillo relleno. Una sola selección por panel. Las clases salen de `GET /api/catalog/classes`; las subclases son las de la clase elegida. Al cambiar de clase se **limpia** la subclase elegida.
- En "Aleatorio" y "Diverso" **no se muestra** la fila 2.

**Fila 3:**
- Botón **Generar grupo de 4 aleatorio** (primario amarillo) + texto atenuado al lado: "Clases y subclases distintas entre sí".

**Reglas de estado de "Añadir":**
- Aleatorio / Diverso: habilitado siempre (si hay <10 PJ).
- Por clase: habilitado solo si hay clase elegida.
- Por subclase: habilitado solo si hay clase **y** subclase elegidas.
- Con 10 PJ: deshabilitado, con tooltip "Máximo 10 personajes".
- Mientras genera: deshabilitado y con indicador de carga.
- En modo edición: todo el panel (modo, chips, Añadir, Generar) queda **deshabilitado y atenuado** (no se oculta).
- Los errores se muestran en un aviso **inline** dentro del panel; nunca sustituyen el resto de la pantalla.

### 4.4 Apartado 3: tarjeta de PJ en modo lectura (`PartyGrid` + `CharacterCard`)

```css
.party-grid {
  display: grid;
  gap: 0.75rem;
  grid-template-columns: repeat(auto-fill, minmax(max(14rem, calc((100% - 4 * 0.75rem) / 5)), 1fr));
}
```
Esto da **máximo 5 columnas** y baja solo si no cabe. Las tarjetas de una fila tienen la misma altura (`align-items: stretch`). Con 10 PJ salen 2 filas de 5.

Tarjeta, de arriba abajo, exactamente en este orden:
```
┌────────────────────────────────┐
│ Aldric Vance            [Nv.5] │  1. nombre (negrita) + badge de nivel (borde y texto amarillos)
│ Rogue / Arcane_trickster       │  2. Clase / Subclase (texto normal, pequeño)
│ Humano · Criminal              │  3. Raza · Trasfondo (atenuado, pequeño)
│ ┌──────────┐ ┌──────────┐      │
│ │ HP       │ │ CA       │      │  4. dos cajas iguales: etiqueta pequeña atenuada,
│ │ 50/50    │ │ 15       │      │     valor en fuente mono
│ └──────────┘ └──────────┘      │
│ FUE DES CON INT SAB CAR        │  5. seis cajitas en una sola fila: etiqueta arriba,
│  10  16  12  14  10  14        │     valor mono debajo
│ ATAQUES                        │  6. etiqueta de sección (mayúsculas, atenuada, pequeña)
│ Daga 1d4                       │     un ataque por línea: "{name} {damage}"
│ RASGOS                         │  7. etiqueta de sección
│ [Ataque furtivo] [Pericia] ... │     chips pequeños con wrap, solo el nombre
└────────────────────────────────┘
```
Reglas: fondo de panel, borde `1px`, radio ~10px, padding `0.75rem`. Un nombre largo salta de línea (no se corta). Raza o trasfondo vacío → "—". Sin ataques → "—". Sin rasgos → "—". **Sin botones en modo lectura.**

Estado vacío (0 PJ): bloque centrado con icono, título y descripción (claves i18n `empty_title`, `empty_desc`) y un botón **Añadir** que hace lo mismo que el del panel.

### 4.5 Apartado 3: tarjeta de PJ en modo edición (`CharacterCardEdit`)

Se activa para **todas** las tarjetas a la vez al pulsar Editar. Mismo grid, mismo número de columnas. La tarjeta es una columna con `gap ~0.4rem`:
```
┌──────────────────────────────────────┐
│ [Nombre __________] [Nv [ 5 ]] [🗑]  │  nombre = input; nivel = input numérico pequeño (etiqueta `Nv`); 🗑 = icono SVG de papelera
│ Rogue / Arcane_trickster             │  texto atenuado, no editable
│ Raza              Trasfondo          │
│ [Humano_____]     [Criminal____]     │  dos inputs de texto, mitad y mitad
│ HP máx            CA                 │
│ [ 50 ]            [ 15 ]             │  inputs numéricos
│ FUE  DES  CON  INT  SAB  CAR         │
│ [10] [16] [12] [14] [10] [14]        │  6 inputs numéricos pequeños, centrados, SIN flechitas
│ ATAQUES                              │
│ [Daga_____________________]  [×]     │  línea 1 de cada ataque: nombre + botón quitar
│  Dado [1d4 ] Hab. [DES ] Alc. [1,5 m]│  línea 2: dado, habilidad, alcance
│ [ + Añadir ataque ]                  │  botón secundario, borde discontinuo, ancho completo
│ RASGOS (solo lectura)                │
│ [Ataque furtivo] [Pericia]           │  chips, igual que en modo lectura
└──────────────────────────────────────┘
```
Reglas:
- **Editable:** nombre, raza, trasfondo, HP máx, CA, los 6 atributos y los ataques (nombre, dado, habilidad, alcance).
- **No editable:** clase, subclase, rasgos (los rasgos de clase y subclase cambian solos al cambiar el nivel; ver Fase 7b).
- **HP:** solo se edita el máximo; `hp` se iguala a `max_hp` al guardar.
- Validación: HP máx 1-999, CA 1-30, atributos 1-30 (enteros). Valores fuera de rango o vacíos se rechazan y el input se marca en rojo. Nombre vacío → input en rojo.
- Mientras haya algún campo inválido, **Guardar cambios** está deshabilitado.
- Los inputs numéricos usan `inputMode="numeric"` y ocultan los spinners del navegador.
- **Habilidad del ataque:** inspecciona el formato real de los datos. Si son claves (`str`, `dex`…), usa un `<select>` con las 6; si no, input de texto.
- **Añadir ataque:** añade una fila vacía al final. **Quitar (×):** borra esa fila. Al guardar se descartan las filas con nombre vacío.
- **🗑:** elimina el PJ del draft al instante (sin confirmación). Su efecto real solo se aplica al pulsar Guardar cambios; Cancelar lo recupera.
- Cada input lleva `<label>` o `aria-label`.
- Raza/trasfondo **no encontrados** (Fase 8): el input se pinta en rojo (borde y texto) y debajo aparece, en rojo pequeño, "No encontrada en la API D&D 2024: se guarda igual, sin rasgos". Nunca bloquea guardar.
- Si el draft se queda con 0 PJ, Guardar sigue permitido (queda el estado vacío).

### 4.6 Fluidez

- La página ocupa todo el ancho disponible. Si pones un `max-width`, que sea generoso y en `rem`.
- Los apartados 1 y 2 hacen `flex-wrap` si no caben en una línea.
- Prohibido: alturas fijas en tarjetas, `width` en px en tarjetas o paneles, scroll horizontal.
- Se valida con anchos de 1280, 1440 y 1920 px, y como mínimo 1024.

## 5. Especificación funcional

### 5.1 Modelo de datos (ampliar lo existente sin romper campos actuales)

```ts
type AbilityKey = "str" | "dex" | "con" | "int" | "wis" | "cha";
interface PartyAttack { name: string; damage: string; ability: string; range: string }
interface PartyTrait { name: string; source: "class" | "subclass" | "race" | "background" }
interface PartyMember {
  // ya existentes: name, class_key, subclass_key, level, hp, max_hp, ac, abilities, attacks, class_applied
  race: string;
  background: string;
  traits: PartyTrait[];
  race_verified?: boolean | null;       // true = encontrada, false = no encontrada, null/undefined = sin verificar
  background_verified?: boolean | null; // ídem
}
```
`race_verified` y `background_verified` son solo estado de interfaz del draft; no hace falta persistirlos.

### 5.2 Peticiones por acción

Reutiliza `POST /api/party/generate` con los campos que ya envía hoy (`seed`, `reckless_p`, `charge_p`, tomados de `sim_params`):

| Acción | `mode` | Campos extra |
|---|---|---|
| Añadir · Aleatorio | `random` | `size: 1` |
| Añadir · Diverso | `diverse` | `size: 1`, `exclude_class_keys: [clases ya en el grupo]` |
| Añadir · Por clase | `by_class` | `size: 1`, `class_key` |
| Añadir · Por subclase | `by_subclass` | `size: 1`, `class_key`, `subclass_keys: [subclase elegida]` |
| Generar grupo de 4 | `diverse` | `size: 4` (4 clases distintas **y** 4 subclases distintas) |

- `seed`: como hoy (`sim_params.seed`; al añadir uno suelto, `seed + party.length + 1`).
- **Aleatorio:** clase aleatoria con subclase aleatoria de esa clase.
- **Diverso:** elige una clase que **no esté ya en el grupo**. Si ya están todas las clases, permite repetir clase pero con una subclase que no esté en el grupo.
- **Por clase:** la clase elegida con subclase aleatoria de esa clase.
- **Por subclase:** la clase **y la subclase elegidas** (no aleatoria).
- La respuesta debe incluir siempre `race`, `background` y `traits` (Fase 2). Si el backend no lo cumple, se arregla en el backend.
- **Generar grupo de 4** reemplaza el grupo completo. Si ya hay PJ, muestra antes un diálogo de confirmación ("Esto reemplazará el grupo actual. ¿Continuar?").
- **Añadir nunca reemplaza el grupo.**

### 5.3 Edición (draft)

1. `Editar` → `party_edit = { active: true, draft: structuredClone(party) }`.
2. Los inputs modifican solo el draft.
3. `Cancelar` → descarta el draft y sale del modo edición (sin confirmación).
4. `Guardar cambios` → valida, copia el draft a `party` y sale del modo edición.

## 6. Fases

### Paso previo: crear la skill de formato (antes de la Fase 0)
**Objetivo:** dejar en el repo una skill de opencode que recoja los invariantes de formato de esta pantalla (estructura, tarjetas, diseño fluido, i18n, prohibiciones y formato de informe), para recargarlos al empezar cada fase sin depender de releer este documento entero.

1. Crea **exactamente** este fichero: `.opencode/skills/party-screen-spec/SKILL.md`. La carpeta debe llamarse igual que el `name` de la skill. Copia el contenido **tal cual** del **Anexo A** de este documento, **sin añadir, quitar ni "mejorar" nada**. Si el repo ya usa `.claude/skills/` o `.agents/skills/` como convención, pregúntame antes de elegir otra ruta.
2. Comprueba que el frontmatter es válido: `name` coincide con la carpeta (solo minúsculas, números y guiones) y `description` tiene entre 1 y 1024 caracteres. Si `.gitignore` excluye `.opencode/`, avísame.
3. Carga la skill con `skill({ name: "party-screen-spec" })` y pega las 5 primeras líneas que ves. Si no aparece en la lista de skills, dímelo (puede hacer falta que yo reinicie opencode) y espera.
4. **No hagas nada más:** no leas el resto del repo ni toques código. Para y espera mi OK.

**Criterios de aceptación:** el fichero existe en esa ruta con el contenido exacto del Anexo A; la skill se carga con la herramienta `skill`; no se ha tocado ningún otro fichero.

### Fase 0: Reconocimiento y comprobación de comprensión (SOLO LECTURA)
Lee `PartyZone`, `PartyHeader`, `MemberCardView`, `PartyMemberCard`, `BatchEditModal`, `InlineCharacterEditor`, `EditorPanel`, `encounterStore.ts`, los endpoints `/api/catalog/classes` y `/api/party/generate`, los templates de personajes, `es.json`, `en.json`, los CSS globales y los tests relacionados. Entrega:

**A. Comprensión del diseño.** Antes de nada, describe con tus palabras (máx. 15 líneas en total) cómo será cada uno de los 3 apartados y qué cambia al pulsar Editar. Señala cualquier cosa de este documento que te parezca ambigua o contradictoria.

**B. Informe técnico:**
1. Dónde existen ya raza, trasfondo y rasgos en los datos, y por qué los templates que se usan al **añadir** PJ no los traen.
2. Qué hay que cambiar en el backend para cumplir 5.2.
3. Qué usos hay **fuera de esta pantalla** de: `editor` / `open_editor`, `EditorPanel`, `InlineCharacterEditor`, `BatchEditModal`, `PartyMemberCard`, `MemberCardView`, `PartyHeader`, `PartyMode` con valor `manual`.
4. Qué clases CSS y variables existen y reutilizarás.
5. Qué tests existen y cuáles se verán afectados.

**Criterio de aceptación:** A y B entregados, ningún fichero modificado. Yo corrijo tu comprensión si hace falta antes de seguir.

### Fase 1: Retirar la pantalla antigua (primer cambio de código)
1. Crea la rama de trabajo si no existe (regla 2).
2. Borra `PartyHeader`, `MemberCardView`, `PartyMemberCard`, `BatchEditModal`, `InlineCharacterEditor` y `EditorPanel` **solo si el informe de la Fase 0 confirma que nada fuera de esta pantalla los usa**. Si algo los usa, no los borres y pregúntame.
3. Reduce `PartyZone.tsx` a un **esqueleto mínimo** que mantenga su export (para que el resto de la app compile): un contenedor `div` con el título "Grupo" como texto provisional. **Sin lógica, sin fetch, sin copiar nada del código antiguo.**
4. Si el estado `editor` / `open_editor` del store solo lo usaban los componentes borrados, déjalo anotado para quitarlo en la Fase 3; si no, no lo toques.
**Criterios:** los ficheros antiguos ya no existen; `PartyZone` es un esqueleto; la app compila (typecheck y build limpios) aunque la pantalla esté casi vacía.

### Fase 2: Datos y backend
1. Haz que el alta de PJ (`/api/party/generate`, cualquier modo, también `size:1`) devuelva `race`, `background` y `traits`.
2. `traits`: lista de `{name, source}`. Los de clase y subclase son los de los niveles hasta el nivel del PJ; los de raza y trasfondo salen de los datos del template.
3. Añade `exclude_class_keys` al endpoint y la lógica de Diverso de 5.2.
4. Garantiza que `mode:"diverse", size:4` devuelve 4 clases distintas y 4 subclases distintas.
5. Verifica `by_subclass` (clase y subclase exactas) y `by_class`.
**Criterios:** las 5 peticiones de la tabla 5.2 devuelven datos correctos (pruébalas con ejemplos reales y pega las respuestas resumidas); no se rompe ningún otro consumidor del endpoint.
**Prohibido:** cambiar el nivel de los PJ generados (conservan el del template) o generar nombres.

### Fase 3: Tipos y store
1. Amplía `PartyMember` (5.1) y la normalización de `members` en el front.
2. Quita `manual` de `PartyMode` y del valor por defecto (nuevo defecto: `random`), tras comprobar con grep todos los usos.
3. Añade `party_edit` con `begin_party_edit`, `cancel_party_edit`, `save_party_edit`, `update_draft_member(idx, patch)`, `remove_draft_member(idx)`, `add_draft_attack(idx)` y `remove_draft_attack(idx, attackIdx)`.
4. Quita el estado `editor` / `open_editor` si la Fase 1 anotó que ya no lo usa nadie.
**Criterios:** typecheck limpio.

### Fase 4: Apartado 1, barra de título
1. Crea `PartyTitleBar.tsx` según 4.2 (modo lectura y modo edición).
2. Móntalo en `PartyZone.tsx`, con un placeholder vacío para los apartados 2 y 3.
**Criterios:** título y contador correctos (0 a 10); Editar alterna entre los dos estados de la barra; Cancelar y Guardar cambios salen del modo edición; claves i18n `es` y `en` añadidas.

### Fase 5: Apartado 2, panel de añadir
1. Crea `AddMembersPanel.tsx` según 4.3: selector segmentado, chips y las tres filas.
2. Implementa las 5 acciones de 5.2.
3. Carga de clases y subclases desde `/api/catalog/classes`.
4. Implementa las reglas de habilitado, el tope de 10, el estado de carga y el aviso de error inline.
5. Deshabilita todo el panel en modo edición.
**Criterios:** cada modo añade exactamente lo especificado (comprueba al menos 6 altas por modo); Diverso no repite clase mientras queden libres; Por subclase respeta la subclase elegida; Añadir se deshabilita en los casos de 4.3; Generar 4 reemplaza con confirmación y devuelve 4 clases y 4 subclases distintas.
**Prohibido:** mostrar semilla, texto descriptivo del modo o un modo Manual.

### Fase 6: Apartado 3, tarjetas en modo lectura
1. Crea `PartyGrid.tsx` (con el CSS de 4.4) y `CharacterCard.tsx` según 4.4.
2. Implementa el estado vacío.
**Criterios:** tarjetas con los 7 bloques en el orden indicado; 5 columnas máx. a 1440 px; 10 PJ → 2 filas de 5; ninguna altura ni anchura fija; ataques y rasgos se muestran completos.

### Fase 7: Modo edición de las tarjetas
1. Crea `CharacterCardEdit.tsx` según 4.5 y haz que `PartyGrid` use `CharacterCard` o `CharacterCardEdit` según `party_edit.active`.
2. Conecta cada input al draft (store o estado local con commit al guardar; decide y justifícalo).
3. Implementa las validaciones de 4.5, añadir/quitar ataques, papelera, Cancelar y Guardar.
**Criterios:** en edición todas las tarjetas son editables a la vez; clase, subclase y rasgos no son editables (el nivel se habilita en la Fase 7b); Guardar con campos inválidos está deshabilitado; Cancelar restaura todo (incluidos PJ borrados y ataques añadidos o quitados); Guardar persiste los cambios y `hp` queda igual a `max_hp`.

### Fase 7b: Nivel editable y rasgos por nivel (enmienda, tras la Fase 7)
**Qué cambia:** en modo edición el nivel pasa de badge a input numérico. Al cambiarlo, los **rasgos de clase y subclase** se recalculan según la clase, la subclase y el nuevo nivel del PJ. **Nada más se recalcula**: HP, CA, atributos y ataques siguen siendo campos libres. Los rasgos con `source` `race` o `background` **no se tocan** (los gestiona la Fase 8).

**7b-0: Skill y reconocimiento (SOLO LECTURA salvo la skill).**
1. Esta enmienda cambia una regla de diseño (el nivel ya no es de solo lectura). **Queda autorizado, solo ahora,** sustituir el contenido de `.opencode/skills/party-screen-spec/SKILL.md` por el **Anexo A actualizado** de este documento (copia tal cual). Muéstrame el diff antes de dar la fase por terminada.
2. Reconocimiento, sin modificar código. Responde con datos reales del repo:
   - ¿Dónde están hoy los rasgos de **clase** y de **subclase** por nivel (JSON de catálogo, base de datos, templates, `class_applied`, otra cosa)? ¿Cómo calcula hoy el backend el campo `traits` (Fase 2) y se puede reutilizar esa lógica?
   - ¿Hay datos de rasgos por nivel para **todas** las clases y **todas** las subclases del catálogo? Lista las que **no** tengan datos (p. ej. subclases fuera del SRD como Rune Knight, Hexblade o Trickery Domain). **No uses la API D&D 2024 para esto:** no cubre todas las subclases.
   - ¿Con qué nivel mínimo se obtiene la subclase en cada clase y está ese dato en el catálogo?
   - ¿Los rasgos que escalan o se repiten (p. ej. Ataque furtivo) aparecen una vez por nivel o ya vienen deduplicados?
   - Propón **una** fuente de datos y una forma de calcular los rasgos, justificando por qué, y señala qué habría que **añadir** si faltan datos.
3. **Para y espera mi OK.** No implementes nada de 7b-1 en adelante hasta que te lo diga.

**7b-1: Backend.**
- Endpoint nuevo (o ampliación del existente, según el informe) que reciba `class_key`, `subclass_key` y `level` y devuelva `{ traits: [{ name, source }], missing: boolean }` con solo rasgos de `source` `class` y `subclass`, **ordenados por nivel de obtención, sin duplicados** y solo hasta el nivel indicado.
- `level` debe ser un entero de 1 a 20; si no, responde 422. Si el nivel es menor que el de la subclase, devuelve solo los de clase. Si faltan datos de esa clase o subclase, devuelve la parte que haya y `missing: true` (nunca un error 500).
- Reutiliza la lógica de la Fase 2 para que el alta de PJ y este endpoint den **exactamente los mismos rasgos** para el mismo (clase, subclase, nivel). Añade un test que lo compruebe.
- Los PJ nuevos conservan el nivel de su template: la generación no cambia.

**7b-2: Store y draft.**
- Acción `set_draft_level(idx, level)`: actualiza `level` del draft. Los rasgos del draft con `source` `class` o `subclass` se reemplazan cuando llega la respuesta del backend; los de `race` y `background` se conservan.
- Estado de interfaz por PJ del draft (no se persiste): `traits_status: "idle" | "loading" | "error"`.
- Petición con **debounce de 500 ms** al escribir un entero válido. **Ignora respuestas obsoletas** (identificador de petición por PJ). Si el usuario borra el campo o escribe un valor inválido, no se lanza petición y se conservan los rasgos actuales.
- **Cancelar** revierte nivel y rasgos al estado original. **Guardar cambios** aplica el nivel y los rasgos del draft.

**7b-3: Interfaz (`CharacterCardEdit`).**
- En la primera línea de la tarjeta: `[Nombre ______] [Nv [ 5 ]] [🗑]`. El input de nivel es numérico, pequeño, con `inputMode="numeric"`, sin spinners y con `aria-label` "Nivel".
- Validación: entero de 1 a 20. Inválido o vacío → input en rojo, mensaje `level_invalid` y **Guardar cambios deshabilitado** (igual que HP, CA y atributos).
- Los chips de **Rasgos** se actualizan en vivo. Mientras `traits_status` sea `loading`, los chips se atenúan y aparece el texto `traits_updating` (pequeño, junto a la etiqueta "Rasgos"). Sin saltos bruscos de altura.
- Si falla la petición (`error`): se mantienen los rasgos anteriores, aparece discretamente `traits_update_failed` y **no se bloquea guardar**. Si la respuesta trae `missing: true`, se muestran los rasgos disponibles sin ningún aviso especial.
- Modo lectura: sin cambios (badge `Nv.N`).
- **Prohibido:** recalcular HP, CA, atributos o ataques; tocar rasgos de raza o trasfondo; permitir editar clase o subclase.

**7b-4: Tests.** Actualiza los tests que asumían nivel no editable y añade:
- backend: niveles 1, 3, 5 y 20; subclase sin rasgos; nivel fuera de rango (422); mismos rasgos que el alta de PJ;
- store: `set_draft_level` conserva rasgos de raza y trasfondo; Cancelar revierte nivel y rasgos;
- interfaz (fetch mockeado): al cambiar el nivel se actualizan los chips; una respuesta obsoleta se ignora; un error conserva los rasgos y no bloquea guardar; un nivel inválido deshabilita Guardar.

**Criterios de aceptación de la Fase 7b:** skill actualizada (diff mostrado); informe de 7b-0 aprobado por mí; las cuatro subfases implementadas en orden con mi OK entre 7b-0 y el resto; HP, CA, atributos y ataques intactos al cambiar el nivel; typecheck, lint, build y tests en verde; autocomprobación de la skill pegada.

### Fase 8: Raza y trasfondo contra la API D&D 2024
API: `https://www.dnd5eapi.co/api/2024` (SRD 5.2, sin autenticación, solo GET, admite `?lang=`). **No asumas los nombres de las colecciones:** haz `GET` a esa URL raíz y usa las que existan (se esperan algo como `species`, `backgrounds` y `traits`/`features`).
1. Disparador: al salir del campo (`onBlur`) o con debounce de 600 ms al escribir. Si el texto está vacío: sin rojo y se quitan los rasgos de ese origen.
2. Normaliza (trim, minúsculas, sin tildes) y compara con el `index` y el `name` de cada elemento de la colección (cacheada por sesión). Si los datos de la app están en español y los de la API en inglés, prueba también con `?lang=es` si existe y documenta qué has hecho.
3. **Encontrada:** pide el detalle, extrae solo los **nombres** de los rasgos, sustituye los `traits` del PJ con ese `source` (`race` o `background`) y pon `*_verified = true`.
4. **No encontrada:** `*_verified = false`, se quitan los rasgos de ese origen y el campo se ve en rojo con el aviso de 4.5. **Nunca bloquea** editar ni guardar.
5. **Error de red o timeout:** `*_verified = null`, se mantienen los rasgos existentes, sin rojo y sin bloquear.
6. Ignora respuestas obsoletas (si el usuario siguió escribiendo, descarta la respuesta vieja).
7. Preferible hacer las llamadas desde el backend (proxy con caché) para evitar CORS y repeticiones. Decide tras leer el código y justifícalo.
**Criterios:** probado con una raza válida, una inventada y la API caída (simulada); los chips de rasgos de la tarjeta de edición se actualizan en vivo.

### Fase 9: Limpieza final
1. Elimina CSS huérfano y claves i18n sin uso (`seed`, `modes.label`, textos antiguos, etc.).
2. Revisa que no queden `// @ts-ignore` ni `any` nuevos introducidos por estas fases.
3. Compara lo implementado con la skill `party-screen-spec`. Si algo difiere, **no la edites por tu cuenta**: enséñame el diff propuesto. La skill se queda en el repo, no se borra.
**Criterios:** build, lint y typecheck limpios; sin estilos ni claves huérfanas; skill coherente con lo implementado.

### Fase 10: Tests (obligatoria y última)
Ejecuta los tests existentes y **actualízalos** a la nueva UI. **Prohibido borrarlos o saltarlos** para que pasen. Añade tests para:
- los 4 modos de Añadir, incluida la lógica de Diverso;
- Generar grupo de 4 (con confirmación y reemplazo);
- tope de 10 PJ;
- Editar → modificar → Cancelar (restaura) y Editar → modificar → Guardar (persiste);
- añadir y quitar ataques, y borrar PJ en edición;
- validaciones de HP, CA y atributos;
- el nivel editable y su efecto sobre los rasgos (ver Fase 7b);
- raza/trasfondo con la API mockeada (encontrada, no encontrada, error).
**Criterios:** typecheck, lint, build y tests en verde; pega el resumen de resultados.

## 7. Textos i18n (claves nuevas bajo `encounter.party.*`; reutiliza las existentes `stats.str…cha`)

| Clave | es | en |
|---|---|---|
| `title` | Grupo | Party |
| `edit` | Editar | Edit |
| `edit_mode` | Modo edición | Edit mode |
| `cancel` | Cancelar | Cancel |
| `save` | Guardar cambios | Save changes |
| `mode.label` | Modo: | Mode: |
| `mode.random` | Aleatorio | Random |
| `mode.diverse` | Diverso | Diverse |
| `mode.by_class` | Por clase | By class |
| `mode.by_subclass` | Por subclase | By subclass |
| `add` | Añadir | Add |
| `generate4` | Generar grupo de 4 aleatorio | Generate random party of 4 |
| `generate4_hint` | Clases y subclases distintas entre sí | Different classes and subclasses |
| `panel.class` | Clase | Class |
| `panel.subclass_of` | Subclase de {{class}} | Subclass of {{class}} |
| `panel.pick_class_first` | Elige una clase primero | Pick a class first |
| `max_reached` | Máximo 10 personajes | Maximum 10 characters |
| `confirm_replace` | Esto reemplazará el grupo actual. ¿Continuar? | This will replace the current party. Continue? |
| `hp` / `hp_max` | HP / HP máx | HP / Max HP |
| `ac` | CA | AC |
| `attacks_title` | Ataques | Attacks |
| `attack.add` | Añadir ataque | Add attack |
| `attack.remove` | Quitar ataque | Remove attack |
| `attack.dice` / `attack.ability` / `attack.range` | Dado / Hab. / Alcance | Dice / Abil. / Range |
| `traits_title` | Rasgos | Traits |
| `race` / `background` | Raza / Trasfondo | Race / Background |
| `origin_not_found` | No encontrada en la API D&D 2024: se guarda igual, sin rasgos | Not found in the D&D 2024 API: saved anyway, no traits |
| `delete` | Eliminar | Delete |
| `level_badge` | Nv.{{level}} | Lv.{{level}} |
| `level` | Nivel | Level |
| `level_invalid` | Nivel entre 1 y 20 | Level between 1 and 20 |
| `traits_updating` | Actualizando rasgos… | Updating traits… |
| `traits_update_failed` | No se pudieron actualizar los rasgos; se mantienen los anteriores | Could not update traits; previous ones kept |
| `empty_title` / `empty_desc` | (redáctalos tú, breves) | (write them briefly) |
| `name` | Nombre | Name |
| `name_placeholder` | Nombre del PJ | Character name |
| `race_placeholder` | Ej: Humano | E.g. Human |
| `background_placeholder` | Ej: Criminal | E.g. Criminal |
| `level_help` | Nivel (1-20). Al cambiarlo se recalculan los rasgos de clase y subclase. | Level (1-20). Changing it recalculates only class and subclass traits. |
| `attack.name` | Nombre | Name |
| `no_traits` | — | — |
| `error_name_required` | El nombre es obligatorio | Name is required |
| `error_hp_range` | PV deben ser entre 1 y 999 | Max HP must be between 1 and 999 |
| `error_ac_range` | CA debe ser entre 1 y 30 | AC must be between 1 and 30 |
| `error_ability_range` | Los atributos deben ser entre 1 y 30 | Abilities must be between 1 and 30 |

## 8. Interpretaciones PROHIBIDAS

- ❌ Reutilizar, adaptar o "reaprovechar" código de los componentes antiguos.
- ❌ Dejar un modo "Manual" o un texto de descripción del modo.
- ❌ Mostrar la semilla en esta pantalla.
- ❌ Traducir o reformatear las claves de clase y subclase.
- ❌ Permitir editar la clase, la subclase o los rasgos directamente (los rasgos solo cambian por nivel o por raza/trasfondo).
- ❌ Recalcular HP, CA, atributos o ataques al cambiar el nivel.
- ❌ Usar un modal o un panel lateral para editar (la edición es **dentro de cada tarjeta**).
- ❌ Botones de editar por tarjeta en modo lectura (la edición se activa solo desde Editar del Apartado 1).
- ❌ Cortar listas de ataques o rasgos con "+N más".
- ❌ Más de 5 columnas, o tarjetas con ancho o alto fijo.
- ❌ Bloquear guardar porque la raza o el trasfondo no existan en la API.
- ❌ Reemplazar el grupo con "Añadir" (solo "Generar grupo de 4" reemplaza).
- ❌ Borrar o saltar tests existentes para que pasen.
- ❌ Añadir dependencias o refactorizar partes ajenas a esta pantalla.
- ❌ Empezar una fase sin mi OK a la anterior.
- ❌ Modificar la skill `party-screen-spec` por tu cuenta (solo el Paso previo la crea; los cambios posteriores los apruebo yo).
- ❌ Entregar una fase sin haber cargado la skill ni pegado su autocomprobación.

## 9. QA manual final (marca cada punto)

1. Grupo vacío → estado vacío con botón Añadir; contador `(0/10)`.
2. Añadir 1 PJ en cada uno de los 4 modos; comprobar clase y subclase resultantes.
3. Llegar a 10 → Añadir deshabilitado con tooltip; Generar 4 reemplaza con confirmación.
4. Editar → cambiar nombre, raza, HP, CA, atributos y un ataque; añadir y quitar un ataque; borrar un PJ → **Cancelar** → todo vuelve a como estaba.
5. Repetir el punto 4 y pulsar **Guardar** → se ven los cambios en las tarjetas; `hp = max_hp`.
6. Escribir una raza inventada → campo en rojo, y se puede guardar igual.
7. Anchos 1920 / 1440 / 1280 / 1024: sin scroll horizontal, sin solapes, máx. 5 columnas.

---

## Anexo A: contenido EXACTO de `.opencode/skills/party-screen-spec/SKILL.md`

Copia lo que hay dentro del bloque (desde la primera línea `---` hasta el final), sin el cercado de cuatro acentos graves.

````markdown
---
name: party-screen-spec
description: 'Reglas de formato visual, estructura y entrega de la pantalla "Grupo" (3 apartados apilados - barra de título, panel de añadir personajes y rejilla de tarjetas de PJ con modo edición global). Cárgala siempre antes de crear o modificar cualquier fichero de la carpeta components/party, el estado de grupo del store, sus textos i18n o sus tests, y antes de redactar el informe de cada fase.'
---

# Formato de la pantalla "Grupo"

**Fuente de verdad:** `PLAN_GRUPO.md` (raíz del repo). Esta skill resume los invariantes. Si algo de aquí contradice a `PLAN_GRUPO.md`, manda `PLAN_GRUPO.md`. Si dudas, pregunta; no improvises el diseño.

## 1. Estructura: siempre 3 apartados apilados, en este orden

1. **Barra de título:** `GRUPO (n/10)` a la izquierda y botón `Editar` a la derecha. En modo edición: texto atenuado "Modo edición" y, en lugar de Editar, `Cancelar` + `Guardar cambios`.
2. **Panel "Añadir"** (un solo panel con borde):
   - Fila 1: `Modo:` + 4 botones segmentados (Aleatorio, Diverso, Por clase, Por subclase; solo uno activo) + `Añadir` pegado a la derecha.
   - Fila 2 (solo Por clase y Por subclase): Por clase = un panel "Clase"; Por subclase = dos paneles lado a lado (grid `3fr 2fr`) "Clase" y "Subclase de {Clase}". Los elementos son chips con `aria-pressed`.
   - Fila 3: `Generar grupo de 4 aleatorio` + texto atenuado "Clases y subclases distintas entre sí".
3. **Rejilla de tarjetas de PJ** (máximo 5 columnas, máximo 10 PJ = 2 filas).

## 2. Tarjeta en modo lectura: orden fijo, de arriba abajo

1. Nombre (negrita) + badge de nivel `Nv.N` (borde y texto amarillos).
2. `Clase / Subclase` con las **claves sin traducir** (primera letra en mayúscula).
3. `Raza · Trasfondo` (atenuado).
4. Dos cajas iguales: HP (`hp/max_hp`) y CA.
5. Seis cajitas en una fila: FUE DES CON INT SAB CAR.
6. Ataques: uno por línea, `Nombre 1d4`. Todos, sin "+N más".
7. Rasgos: chips con solo el nombre. Todos.
Sin botones en modo lectura. Campo vacío -> "—".

## 3. Tarjeta en modo edición (todas a la vez)

- **Editable:** nombre, raza, trasfondo, HP máx (hp = max_hp al guardar), CA, 6 atributos, ataques (nombre, dado, habilidad, alcance; botón `+ Añadir ataque`; `×` por ataque).
- **Nivel:** input numérico pequeño (1-20, entero) junto al nombre. Al cambiarlo se recalculan **solo** los rasgos de clase y subclase (con espera de ~500 ms); HP, CA, atributos y ataques no se tocan. Los rasgos de raza y trasfondo se conservan.
- **No editable:** clase, subclase, rasgos.
- Papelera por tarjeta (borra del draft; se aplica al guardar).
- Validación: nivel 1-20, HP máx 1-999, CA 1-30, atributos 1-30 enteros, nombre no vacío. Campo inválido en rojo y `Guardar cambios` deshabilitado.
- Raza o trasfondo no encontrados en la API D&D 2024: input en rojo + aviso. **Nunca bloquea guardar.**
- Cancelar descarta todo el draft sin confirmación.

## 4. Reglas de código y diseño

- **Fluido:** la rejilla usa `repeat(auto-fill, minmax(max(14rem, calc((100% - 4 * 0.75rem) / 5)), 1fr))`. Prohibidos width/height fijos en px en tarjetas y paneles. Sin scroll horizontal. Usa rem, %, fr, minmax.
- **Color:** variables CSS del repo (`--color-*`). `Editar`, `Añadir` y `Generar grupo de 4 aleatorio` usan el **mismo amarillo** (`btn-primary`). Error en rojo suave.
- **i18n:** todo texto visible por `encounter.party.*` en `es.json` y `en.json`. Nada hardcodeado.
- **Archivos:** código nuevo solo en `components/party/` (ruta real acordada en la Fase 0). Componentes: `PartyZone`, `PartyTitleBar`, `AddMembersPanel`, `PartyGrid`, `CharacterCard`, `CharacterCardEdit`.
- Sin dependencias nuevas. Sin `any` ni `@ts-ignore` nuevos. No tocar nada fuera de esta pantalla.
- El **nivel** solo se edita en modo edición (1-20) y solo recalcula rasgos de clase y subclase. Los PJ nuevos conservan el nivel de su template. Los **nombres** vienen de los templates (no se generan).

## 5. Prohibido

Modo Manual; recalcular HP, CA, atributos o ataques al cambiar el nivel; semilla visible; texto descriptivo del modo; traducir claves de clase o subclase; modal o panel lateral de edición; botones por tarjeta en modo lectura; "+N más"; más de 5 columnas; bloquear guardar por la API; que `Añadir` reemplace el grupo (solo reemplaza `Generar grupo de 4`); reutilizar código de los componentes antiguos; borrar o saltar tests; empezar una fase sin OK.

## 6. Autocomprobación antes de entregar cada fase

Sustituye `<RUTA>` por la carpeta real de `components/party/` y pega el resultado. Cada coincidencia debe justificarse o corregirse.

```bash
# 1) tamaños fijos en px (debe salir vacío)
grep -rnE "(^|[^-])(width|height)[[:space:]]*:[[:space:]]*[0-9.]+px" <RUTA>
# 2) any / ts-ignore nuevos (debe salir vacío)
grep -rnE "@ts-ignore|: any|as any" <RUTA>
# 3) restos prohibidos (solo se admite enviar `seed` en la petición; nunca renderizarlo)
grep -rniE "manual|semilla|seed" <RUTA>
# 4) posible texto hardcodeado en JSX (revisar cada coincidencia)
grep -rnE ">[[:space:]]*[A-Za-z][^<{}]{2,}<" <RUTA>
```

## 7. Formato de informe al terminar cada fase

```
## Fase N: <título>
Ficheros: creados [...] · modificados [...] · borrados [...]
Comandos: typecheck OK/FALLA · lint OK/FALLA · build OK/FALLA · tests OK/FALLA/no aplica
Autocomprobación (sección 6): <resultado pegado>
Criterios de aceptación:
- [OK/FALLA] criterio 1
- [OK/FALLA] criterio 2
Verificación visual: capturas hechas / NO verificado visualmente
Dudas o desviaciones: <lista o "ninguna">
Espero tu OK para la Fase N+1. No avanzo hasta recibirlo.
```
````
