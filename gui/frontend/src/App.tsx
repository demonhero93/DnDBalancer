import { changeLanguage, getCurrentLanguage } from "./i18n";
import i18n from "./i18n";
import { EncounterPage } from "./pages/EncounterPage";
import { Header } from "./components/Header";
import { ThemeProvider, useTheme } from "./context/ThemeContext";
import { useEffect, useState } from "react";

function AppContent() {
  const { theme, toggleTheme } = useTheme();
  const [i18nReady, setI18nReady] = useState(false);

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
      <div className="app flex flex-col min-h-screen">
        <div className="flex items-center justify-center min-h-[50vh]">
          <span className="text-muted">Cargando...</span>
        </div>
      </div>
    );
  }

  return (
    <div className="app flex flex-col min-h-screen">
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