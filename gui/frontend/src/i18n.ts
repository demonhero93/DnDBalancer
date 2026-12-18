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

const resources: Record<Locale, { translation: Record<string, unknown> }> = {
  es: { translation: esTranslations as Record<string, unknown> },
  en: { translation: enTranslations as Record<string, unknown> },
};

const readyPromise = Promise.resolve();

i18n
  .use(initReactI18next)
  .init({
    lng: detectInitialLanguage(),
    fallbackLng: "es",
    supportedLngs: locales,
    ns: ["translation"],
    defaultNS: "translation",
    resources,
    interpolation: {
      escapeValue: false,
    },
    react: {
      useSuspense: false,
    },
  });

export async function changeLanguage(lng: Locale) {
  if (!locales.includes(lng)) return;
  await i18n.changeLanguage(lng);
}

export function getCurrentLanguage(): Locale {
  return i18n.language as Locale;
}

export function getReadyPromise() {
  return readyPromise;
}

export default i18n;
