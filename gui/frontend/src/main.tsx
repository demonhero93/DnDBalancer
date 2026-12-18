import React from "react";
import ReactDOM from "react-dom/client";
import App from "./App";
import { getReadyPromise } from "./i18n";
import "./styles/tokens.css";
import "./styles/themes.css";
import "./styles/globals.css";

// Esperar a que i18n esté listo antes de renderizar
getReadyPromise().then(() => {
  ReactDOM.createRoot(document.getElementById("root")!).render(
    <React.StrictMode>
      <App />
    </React.StrictMode>
  );
});