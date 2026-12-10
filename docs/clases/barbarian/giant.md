# Giant (Camino del Gigante, Bigby Presents: Glory of the Giants)

Documentación de implementación en DnDBalancer.

## Rasgos por nivel

| Nivel | Rasgo | Descripción |
|-------|-------|-------------|
| 3 | Giant's Havoc | Al entrar en Furia: elige forma (pick: Colina/Piedra/Hielo/Fuego). Dado de daño 1d6/1d8/1d10/1d12. Alcance +1.5m (no modelado). Efecto por forma |
| 6 | Elemental Cleaver | Armas cuerpo a cuerpo añaden 1d6 daño del tipo de la forma (fuego/frío/ácido/trueno). Se añade al paquete de daño del golpe |
| 10 | Giant Stature | Tamaño Grande: ventaja en pruebas de FUE, desventaja en DEX (solo datos). Alcance +1.5m (no modelado). +1d6 daño extra del tipo de forma |
| 14 | Mighty Impel | Acción bonus: empuja criatura Grande o menor hasta 4.5m (fuerza salvación FUE). Si choca contra sólido → cae Prone + 1d6 del tipo. Gasta uso de Furia |

## Decisiones de simulación

| Decisión | Implementación | Justificación |
|----------|----------------|---------------|
| **Giant's Havoc (3)** | `pick` uniforme entre 4 formas al entrar en Furia. Dado: Hill=1d6, Stone=1d8, Frost=1d10, Fire=1d12. Tipo: bludgeoning/cold/fire. `dynamic_weapons` arma natural con dado correspondiente. Efectos: Hill → derriba (Prone) en crítico; Stone → +1d6 a siguiente ataque contra mismo; Frost → reduce velocidad 3m (no modelado); Fire → 1d6 fuego al golpear. | "Choose one... Hills/Stone/Frost/Fire". Alcance +5ft → no modelado. |
| **Elemental Cleaver (6)** | En `extra_attack_damage`: si arma melee, +1d6 del tipo de forma. Se suma al paquete del golpe (crítico lo duplica). | "Your melee weapons deal an extra 1d6 damage of the type...". |
| **Giant Stature (10)** | Datos: `giant_stature_data = True` (ventaja FUE, desventaja DEX, alcance). En `extra_attack_damage`: +1d6 extra del tipo de forma (además de Cleaver). | "You grow to Large... advantage on Strength checks... extra 1d6 damage". |
| **Mighty Impel (14)** | `MightyImpelAction` (bonus action). Gasta uso de Furia. Objetivos: Grande o menor (CR/Size no modelado → todos). Salvación FUE CD (8+FUE+PB). Fallo → empuja 4.5m (no modelado posición). Si "choca" (pick 50%) → Prone + 1d6 tipo forma. | "Bonus action... Strength save... pushed up to 15 feet... if ends in occupied space, falls prone and takes 1d6". |

## Datos sin efecto

- **Alcance +1.5m (3/10)**: sin posiciones.
- **Frost speed reduction (3)**: sin movimiento.
- **Tamaño Grande (10)**: solo datos (ventaja/desventaja).

## Escenario dorado: `subclase_barbarian_giant_14`

**Nivel:** 14

**PJ:**
- Bárbaro Gigante 14 (FUE 18, CON 16, HP ~150, Furia 5 usos)
- Clérigo aliado 14

**Enemigos:**
- Gladiador (CR 5, HP ~150)
- 3 Ogros (CR 2, HP ~59)

**Semilla:** fija

**Qué prueba:**
- **Giant's Havoc**: pick forma, dado de daño, efecto crítico/ataque/velocidad/fuego
- **Elemental Cleaver**: +1d6 tipo forma en melee
- **Giant Stature**: +1d6 extra tipo forma, datos tamaño Grande
- **Mighty Impel**: bonus action, gasta Furia, salvación FUE, Prone + 1d6

**Verificación:** dorado guardado y comparado.

## Archivos principales

| Archivo | Qué contiene |
|---------|--------------|
| `dnd_sim/rules/classes/barbian/subclasses/giant.py` | `GiantFeatures`, `MightyImpelAction`, `apply_giant`, `GIANT_FEATURES` |
| `tests/clases/barbarian/test_giant.py` | Tests (havoc, cleaver, stature, impel) |