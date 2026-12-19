import i18n from "i18next";
import { initReactI18next } from "react-i18next";

import esTranslations from "./locales/es.json";
import enTranslations from "./locales/en.json";

const locales = ["es", "en"] as const;
type Locale = (typeof locales)[number];

/**
 * Idioma inicial determinista: detección del navegador (es* -> es, resto -> en).
 * Nunca depende del estado de red ni de la carga asíncrona de locales.
 */
function detectInitialLanguage(): Locale {
  if (typeof navigator !== "undefined" && navigator.language) {
    if (navigator.language.toLowerCase().startsWith("es")) return "es";
  }
  return "en";
}

// Flatten nested JSON with dot-notation keys for i18n (keySeparator = ".")
function flattenTranslations(obj: Record<string, unknown>, prefix = ""): Record<string, unknown> {
  const result: Record<string, unknown> = {};
  for (const [key, value] of Object.entries(obj)) {
    const newKey = prefix ? `${prefix}.${key}` : key;
    if (value && typeof value === "object" && !Array.isArray(value)) {
      Object.assign(result, flattenTranslations(value as Record<string, unknown>, newKey));
    } else {
      result[newKey] = value;
    }
  }
  return result;
}

// ALL keys flattened in default namespace (components use useTranslation() with full paths like "encounter.party.title")
const esFlat = flattenTranslations(esTranslations);
const enFlat = flattenTranslations(enTranslations);

const initPromise = i18n
  .use(initReactI18next)
  .init({
    lng: detectInitialLanguage(),
    fallbackLng: "es",
    supportedLngs: locales,
    ns: ["translation"],
    defaultNS: "translation",
    resources: {
      es: { translation: esFlat },
      en: { translation: enFlat },
    },
    interpolation: {
      escapeValue: false,
    },
    react: {
      useSuspense: false,
    },
  });

// Exponer en window para tests E2E (Playwright)
if (typeof window !== "undefined") {
  (window as unknown as { __I18N__: typeof i18n }).__I18N__ = i18n;
}

export async function changeLanguage(lng: Locale) {
  if (!locales.includes(lng)) return;
  await i18n.changeLanguage(lng);
}

export function getCurrentLanguage(): Locale {
  return i18n.language as Locale;
}

export function getReadyPromise() {
  return initPromise;
}

export default i18n;