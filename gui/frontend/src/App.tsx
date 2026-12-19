import { changeLanguage, getCurrentLanguage } from "./i18n";
import i18n from "./i18n";
import { EncounterPage } from "./pages/EncounterPage";
import { Header } from "./components/Header";
import { ThemeProvider, useTheme } from "./context/ThemeContext";
import { useEncounterStore } from "./store/encounterStore";
import { useEffect, useState, useCallback } from "react";

function AppContent() {
  const { theme, toggleTheme } = useTheme();
  const [i18nReady, setI18nReady] = useState(false);
  const party = useEncounterStore(s => s.party);
  const enemies = useEncounterStore(s => s.enemies);
  const simParams = useEncounterStore(s => s.sim_params);

  // Snapshot inicial para detectar cambios sin guardar
  const initialSnapshot = useCallback(() => JSON.stringify({ party, enemies, simParams }), [party, enemies, simParams]);
  const [savedSnapshot, setSavedSnapshot] = useState(initialSnapshot());

  // Actualizar snapshot guardado cuando se guarda explícitamente (ej. al simular)
  useEffect(() => {
    const handleSave = () => setSavedSnapshot(initialSnapshot());
    window.addEventListener("dndsim:save", handleSave);
    return () => window.removeEventListener("dndsim:save", handleSave);
  }, [initialSnapshot]);

  // beforeunload: avisar si hay cambios sin guardar
  useEffect(() => {
    const handleBeforeUnload = (e: BeforeUnloadEvent) => {
      const current = initialSnapshot();
      if (current !== savedSnapshot) {
        e.preventDefault();
        e.returnValue = "";
      }
    };
    window.addEventListener("beforeunload", handleBeforeUnload);
    return () => window.removeEventListener("beforeunload", handleBeforeUnload);
  }, [initialSnapshot, savedSnapshot]);

  useEffect(() => {
    if (i18n.isInitialized) {
      setI18nReady(true);
    } else {
      const handleInitialized = () => setI18nReady(true);
      i18n.on("initialized", handleInitialized);
      return () => i18n.off("initialized", handleInitialized);
    }
  }, []);

  if (!i18nReady) {
    return (
      <div className="app flex flex-col min-h-screen" data-testid="app-loading">
        <div className="flex items-center justify-center min-h-[50vh]">
          <span className="text-muted">Cargando...</span>
        </div>
      </div>
    );
  }

  return (
    <div className="app flex flex-col min-h-screen" data-testid="app-ready">
      <Header
        currentLang={getCurrentLanguage()}
        onLangChange={changeLanguage}
        theme={theme}
        onThemeToggle={toggleTheme}
      />
      <main className="flex-1 p-4">
        <EncounterPage />
      </main>
    </div>
  );
}

export default function App() {
  return (
    <ThemeProvider>
      <AppContent />
    </ThemeProvider>
  );
}