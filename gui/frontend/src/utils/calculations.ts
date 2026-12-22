/**
 * Cálculos del cliente para el editor de personaje.
 * Solo lógica pura sin dependencias de React o stores.
 */

export function getAbilityModifier(score: number): number {
  return Math.floor((score - 10) / 2);
}

export function getProficiencyBonus(level: number): number {
  if (level < 1) return 2;
  if (level < 5) return 2;
  if (level < 9) return 3;
  if (level < 13) return 4;
  if (level < 17) return 5;
  return 6;
}