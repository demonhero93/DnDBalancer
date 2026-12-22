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
