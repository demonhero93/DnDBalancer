import "@testing-library/jest-dom";
import { vi } from "vitest";

// Mock de i18next para tests
vi.mock("../i18n", () => ({
  default: {
    t: (key: string) => key,
    changeLanguage: vi.fn(),
    language: "es",
  },
  changeLanguage: vi.fn(),
  getCurrentLanguage: () => "es",
  getReadyPromise: () => Promise.resolve(),
}));

// Mock de react-i18next
const T_ES: Record<string, string> = {
  "app.name": "DnD Sim",
  "header.tabs.label": "Pestañas",
  "header.tabs.encounter": "Encuentro",
  "header.tabs.results": "Resultados",
  "header.language.label": "Idioma",
  "header.language.es": "ES",
  "header.language.en": "EN",
  "header.theme.toggle_light": "Cambiar a tema claro",
  "header.theme.toggle_dark": "Cambiar a tema oscuro",
  "header.actions.save": "Guardar",
  "header.actions.simulate": "SIMULAR",
  "header.actions.save.tooltip": "Guardar encuentro",
  "header.actions.simulate.tooltip": "Simular encuentro",
};
vi.mock("react-i18next", () => ({
  useTranslation: () => ({
    t: (key: string) => T_ES[key] ?? key,
    i18n: { changeLanguage: vi.fn(), language: "es" },
  }),
  initReactI18next: {
    type: "3rdParty",
    init: vi.fn(),
  },
  I18nextProvider: ({ children }: { children: unknown }) => children,
}));

// Mock de localStorage
const localStorageMock = {
  getItem: vi.fn(),
  setItem: vi.fn(),
  removeItem: vi.fn(),
  clear: vi.fn(),
};
Object.defineProperty(window, "localStorage", { value: localStorageMock });