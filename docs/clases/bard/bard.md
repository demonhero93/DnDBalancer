## Bard / Bardo (PHB 2024)

Base implementada de niveles 1-20. Tablas y funciones puras en
`core/classes/bard.py` (`BARD_*`, `bardic_inspiration_die`,
`font_of_inspiration`, `song_of_rest_die`, `jack_of_all_trades`,
`countercharm`, `magical_secrets_count`, `superior_inspiration`);
el rasgo vive en `rules/classes/bard/features.py` y las acciones bonus
en `rules/classes/bard/actions.py`.
`apply_bard(pj, skills=(), level=None, rng=None, expertise=(),
magical_secrets=(), lista=None)` añade salvaciones de Destreza y Carisma,
3 habilidades validadas, Expertise (niveles 2 y 10), Maestría con Armas (2
armas), Spellcasting completo (CHA, lista `bard`), y las acciones de
nivel 1/2/6. No toca PG, CA ni ataques.

- **Spellcasting (1)**: lanzador completo con Carisma, lista `bard`.
  Trucos conocidos y preparados según tabla PHB 2024. Usa
  `SpellcastingDef` + `aplicar_lanzamiento`.
- **Bardic Inspiration (1)**: `BardicInspirationAction` (acción bonus).
  PB usos (recarga descanso largo), da dado a aliado
  (d6/d8/d10/d12 según nivel). El aliado guarda `bardic_inspiration_die`
  y expira a 10 rondas. `Font of Inspiration` (5) recarga usos en
  descanso corto (`on_short_rest`). `Superior Inspiration` (20) recupera
  1 uso al iniciar combate si 0 (`on_combat_start`).
- **Jack of All Trades (2)**: `modify_check_modifiers` suma mitad PB
  (redondeado abajo) a pruebas de habilidad sin competencia.
- **Song of Rest (2)**: `SongOfRestAction` (dato, no acción). En
  `on_short_rest`, aliados que gasten dados de vida recuperan dado extra
  (d6/d8/d10/d12 según nivel).
- **Expertise (2, 10)**: 2 habilidades en nivel 2, +2 en nivel 10 = 4
  total. Validación igual que Rogue: con `expertise=` se valida
  competencia previa y cupo; sin lista se eligen con `sample`.
- **Countercharm (6)**: `CountercharmAction` (acción bonus, concentra).
  Mientras activo, aliados tienen Ventaja en salvaciones contra
  frightened/charmed (`grant_advantage_on_save`).
- **Magical Secrets (10, 14, 18)**: 2/4/6 hechizos extra de cualquier
  lista, siempre preparados, no cuentan contra límite. Se inyectan en
  `apply_bard` via `magical_secrets` y el caster los prepara gratis.
- **Subclass (3, 6, 14)**: College of Lore / Valor registradas en
  `BARD_CLASS.subclasses`.

Datos sin efecto congelados por test: competencias de arma/armadura
(sencillas, ligeras, hand crossbows, longswords, rapiers, shortswords).

### Cómo añadir una subclase (College)

1. Crear `rules/classes/bard/subclasses/<clave>.py` con
   `SubclassDef(name="<nombre visible>", class_name="bard", min_level=3,
   apply=...)` y su rasgo (`Trait`).
2. Registrarla en `rules/classes/bard/__init__.py` dentro del dict
   `subclasses` de `BARD_CLASS`.
3. Reexportar los símbolos nuevos en `rules/classes/__init__.py` y en la
   fachada `dnd_sim/__init__.py` si son API pública.
4. Tests en `tests/clases/bard/test_<clave>.py` con
   `apply_class(pj, "bard", "<clave>", level=3)`; el contrato de
   registro (nivel mínimo 3, subclase desconocida) está en
   `tests/clases/bard/test_subclases.py`.
5. Actualizar `ARCHITECTURE.md` (tabla de paquetes con fachada) y el
   bloque Bardo de `PASOS-ANTERIORES.txt`.