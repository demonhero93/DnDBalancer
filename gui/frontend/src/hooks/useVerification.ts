import { useState, useCallback } from "react";

interface VerificationResult {
  found: boolean;
  name?: string;
  error?: string;
}

const VERIFICATION_CACHE: Record<string, VerificationResult> = {};

export function useVerification() {
  const [verifying, setVerifying] = useState(false);

  const verifyRace = useCallback(async (name: string): Promise<VerificationResult> => {
    if (!name || !name.trim()) {
      return { found: true, name: name.trim() }; // Vacío es válido (se usará "—")
    }

    const cacheKey = `race_${name.toLowerCase()}`;
    
    // Verificar caché primero
    if (cacheKey in VERIFICATION_CACHE) {
      return VERIFICATION_CACHE[cacheKey];
    }

    setVerifying(true);
    try {
      const response = await fetch(`/api/catalog/races?name=${encodeURIComponent(name)}`);
      const data = await response.json();
      
      const result: VerificationResult = data.found 
        ? { found: true, name: data.name }
        : { found: false, name, error: data.error || "No encontrada en la API D&D 2024" };
      
      // Guardar en caché
      VERIFICATION_CACHE[cacheKey] = result;
      return result;
    } catch (e) {
      const errorResult: VerificationResult = { 
        found: false, 
        name, 
        error: "Error de conexión al verificar raza" 
      };
      VERIFICATION_CACHE[cacheKey] = errorResult;
      return errorResult;
    } finally {
      setVerifying(false);
    }
  }, []);

  const verifyBackground = useCallback(async (name: string): Promise<VerificationResult> => {
    if (!name || !name.trim()) {
      return { found: true, name: name.trim() }; // Vacío es válido
    }

    const cacheKey = `bg_${name.toLowerCase()}`;
    
    // Verificar caché primero
    if (cacheKey in VERIFICATION_CACHE) {
      return VERIFICATION_CACHE[cacheKey];
    }

    setVerifying(true);
    try {
      const response = await fetch(`/api/catalog/backgrounds?name=${encodeURIComponent(name)}`);
      const data = await response.json();
      
      const result: VerificationResult = data.found 
        ? { found: true, name: data.name }
        : { found: false, name, error: data.error || "No encontrada en la API D&D 2024" };
      
      // Guardar en caché
      VERIFICATION_CACHE[cacheKey] = result;
      return result;
    } catch (e) {
      const errorResult: VerificationResult = { 
        found: false, 
        name, 
        error: "Error de conexión al verificar trasfondo" 
      };
      VERIFICATION_CACHE[cacheKey] = errorResult;
      return errorResult;
    } finally {
      setVerifying(false);
    }
  }, []);

  // Limpiar caché (útil para testing)
  const clearCache = useCallback(() => {
    Object.keys(VERIFICATION_CACHE).forEach(key => {
      if (key.startsWith('race_') || key.startsWith('bg_')) {
        delete VERIFICATION_CACHE[key];
      }
    });
  }, []);

  return {
    verifying,
    verifyRace,
    verifyBackground,
    clearCache,
  };
}