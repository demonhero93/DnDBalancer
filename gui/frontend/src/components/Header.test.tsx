import { render, screen } from "@testing-library/react";
import { fireEvent } from "@testing-library/dom";
import { Header } from "./Header";
import { ThemeProvider } from "../context/ThemeContext";
import { I18nextProvider } from "react-i18next";
import i18n from "../i18n";
import { vi, describe, it, expect } from "vitest";

function renderHeader() {
  return render(
    <I18nextProvider i18n={i18n}>
      <ThemeProvider>
        <Header
          currentLang="es"
          onLangChange={vi.fn()}
          theme="dark"
          onThemeToggle={vi.fn()}
        />
      </ThemeProvider>
    </I18nextProvider>
  );
}

describe("Header", () => {
  it("renders app name", () => {
    renderHeader();
    expect(screen.getByText("DnD Sim")).toBeInTheDocument();
  });

  it("renders tab buttons", () => {
    renderHeader();
    expect(screen.getByRole("tab", { name: "Encuentro" })).toBeInTheDocument();
    expect(screen.getByRole("tab", { name: "Resultados" })).toBeInTheDocument();
  });

  it("renders language selector", () => {
    renderHeader();
    expect(screen.getByRole("button", { name: "ES" })).toBeInTheDocument();
    expect(screen.getByRole("button", { name: "EN" })).toBeInTheDocument();
  });

  it("renders action buttons", () => {
    renderHeader();
    expect(screen.getByRole("button", { name: "Guardar" })).toBeInTheDocument();
    expect(screen.getByRole("button", { name: "SIMULAR" })).toBeInTheDocument();
  });

  it("calls onThemeToggle when theme button clicked", () => {
    const onThemeToggle = vi.fn();
    render(
      <I18nextProvider i18n={i18n}>
        <ThemeProvider>
          <Header
            currentLang="es"
            onLangChange={vi.fn()}
            theme="dark"
            onThemeToggle={onThemeToggle}
          />
        </ThemeProvider>
      </I18nextProvider>
    );
    fireEvent.click(screen.getByLabelText("Cambiar a tema claro"));
    expect(onThemeToggle).toHaveBeenCalledTimes(1);
  });
});