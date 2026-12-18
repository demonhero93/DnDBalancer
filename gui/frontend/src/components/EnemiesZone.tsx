import { useEffect, useState, useRef } from "react";
import { useTranslation } from "react-i18next";
import { useEncounterStore } from "../store/encounterStore";

const NS = "encounter.enemies";

export function EnemiesZone() {
  const { t } = useTranslation();
  const { 
    enemies, 
    monsters_cache, 
    monsters_loading, 
    search_query, 
    cr_filter, 
    type_filter, 
    size_filter, 
    page,
    add_enemy,
    change_enemy_count,
    remove_enemy,
    set_monsters_cache,
    set_monsters_loading,
    set_search_query,
    set_cr_filter,
    set_type_filter,
    set_size_filter,
    set_page,
    total_enemies,
    total_xp,
    difficulty_official,
  } = useEncounterStore();

  const [filter_options, set_filter_options] = useState({ cr: [], types: [], sizes: [] });
  const debounceRef = useRef<ReturnType<typeof setTimeout>>();

  // Buscar monstruos con debounce
  useEffect(() => {
    if (debounceRef.current) clearTimeout(debounceRef.current);
    debounceRef.current = setTimeout(async () => {
      set_monsters_loading(true);
      try {
        const params = new URLSearchParams();
        if (search_query) params.set("q", search_query);
        if (cr_filter) params.set("cr", cr_filter);
        if (type_filter) params.set("type", type_filter);
        if (size_filter) params.set("size", size_filter);
        params.set("page", page.toString());
        params.set("page_size", "20");

        const res = await fetch(`/api/catalog/monsters?${params}`);
        if (!res.ok) throw new Error("Failed to fetch monsters");
        const data = await res.json();
        set_monsters_cache(data.monsters);
      } catch (e) {
        console.error(e);
      } finally {
        set_monsters_loading(false);
      }
    }, 300);
    return () => { if (debounceRef.current) clearTimeout(debounceRef.current); };
  }, [search_query, cr_filter, type_filter, size_filter, page, set_monsters_cache, set_monsters_loading]);

  // Cargar opciones de filtros al montar
  useEffect(() => {
    async function fetchFilters() {
      try {
        const res = await fetch("/api/catalog/monsters/meta/filters");
        if (res.ok) {
          const data = await res.json();
          set_filter_options({ cr: data.cr, types: data.types, sizes: data.sizes });
        }
      } catch (e) {
        console.error(e);
      }
    }
    fetchFilters();
  }, []);

  return (
    <div className="zone-content flex flex-col p-4 h-full">
      <div className="flex items-center justify-between mb-4">
        <h2 id="enemies-title" className="text-lg font-display">
          {t(`${NS}.title`)} <span className="text-muted text-sm">({total_enemies()}/20)</span>
        </h2>
      </div>

      <div className="mb-4 space-y-2">
        <input
          type="text"
          placeholder={t(`${NS}.search`)}
          value={search_query}
          onChange={e => { set_search_query(e.target.value); set_page(1); }}
          className="w-full"
          style={{
            background: "var(--color-bg-elevated)",
            color: "var(--color-text)",
            border: "1px solid var(--color-border)",
            borderRadius: "var(--radius-md)",
            padding: "var(--space-2) var(--space-3)",
          }}
        />
        <div className="flex gap-2">
          <select value={cr_filter} onChange={e => { set_cr_filter(e.target.value); set_page(1); }} className="flex-1" style={{
            background: "var(--color-bg-elevated)",
            color: "var(--color-text)",
            border: "1px solid var(--color-border)",
            borderRadius: "var(--radius-md)",
            padding: "var(--space-2) var(--space-3)",
          }}>
            <option value="">{t(`${NS}.filters.cr`)}</option>
            {filter_options.cr.map((cr: string) => (
              <option key={cr} value={cr}>{cr}</option>
            ))}
          </select>
          <select value={type_filter} onChange={e => { set_type_filter(e.target.value); set_page(1); }} className="flex-1" style={{
            background: "var(--color-bg-elevated)",
            color: "var(--color-text)",
            border: "1px solid var(--color-border)",
            borderRadius: "var(--radius-md)",
            padding: "var(--space-2) var(--space-3)",
          }}>
            <option value="">{t(`${NS}.filters.type`)}</option>
            {filter_options.types.map((type: string) => (
              <option key={type} value={type}>{type.charAt(0).toUpperCase() + type.slice(1)}</option>
            ))}
          </select>
          <select value={size_filter} onChange={e => { set_size_filter(e.target.value); set_page(1); }} className="flex-1" style={{
            background: "var(--color-bg-elevated)",
            color: "var(--color-text)",
            border: "1px solid var(--color-border)",
            borderRadius: "var(--radius-md)",
            padding: "var(--space-2) var(--space-3)",
          }}>
            <option value="">{t(`${NS}.filters.size`)}</option>
            {filter_options.sizes.map((size: string) => (
              <option key={size} value={size}>{size}</option>
            ))}
          </select>
        </div>
      </div>

      <div className="flex-1 overflow-y-auto space-y-2">
        {monsters_loading ? (
          <div className="text-center text-muted py-8">{t("common.loading")}</div>
        ) : monsters_cache.length === 0 ? (
          <p className="text-center text-muted py-8">{t(`${NS}.empty`)}</p>
        ) : (
          monsters_cache.map(m => (
            <button
              key={m.index}
              onClick={() => add_enemy(m)}
              className="w-full text-left p-3 rounded transition"
              style={{
                background: "var(--color-bg-elevated)",
                color: "var(--color-text)",
                border: "1px solid var(--color-border)",
                textAlign: "left",
              }}
              disabled={monsters_loading}
            >
              <div className="flex items-center justify-between">
                <span className="font-medium">{m.name}</span>
                <span className="text-xs text-muted">CR {m.cr}</span>
              </div>
              <div className="flex items-center gap-2 text-xs text-muted mt-1">
                <span>{m.type} / {m.size}</span>
                <span>HP {m.hp}</span>
                <span>CA {m.ac}</span>
                {m.legendary && <span className="text-warning">⚔️</span>}
                {m.lair && <span className="text-warning">🏰</span>}
              </div>
            </button>
          ))
        )}
      </div>

      {/* Enemigos seleccionados */}
      {enemies.length > 0 && (
        <div className="mt-4 pt-4 border-t space-y-2" style={{ borderColor: "var(--color-border)" }}>
          <h3 className="text-sm font-medium">{t(`${NS}.selected.title`)} ({total_enemies()}/20)</h3>
          <div className="space-y-1 max-h-40 overflow-y-auto">
            {enemies.map(e => (
              <div key={e.index} className="flex items-center justify-between p-2 rounded" style={{ background: "var(--color-bg-elevated)", border: "1px solid var(--color-border)" }}>
                <div className="flex items-center gap-2 flex-1 min-w-0">
                  <span className="font-medium truncate">{e.name}</span>
                  <span className="text-xs text-muted">CR {e.cr}</span>
                  {e.legendary && <span className="text-warning text-xs">⚔️</span>}
                  {e.lair && <span className="text-warning text-xs">🏰</span>}
                </div>
                <div className="flex items-center gap-2">
                  <button onClick={() => change_enemy_count(e.index, -1)} className="btn-secondary p-1 text-xs" style={{ minWidth: "28px" }} aria-label={t(`${NS}.selected.decrease`)}>−</button>
                  <span className="font-mono tabular-nums w-8 text-center">{e.count}</span>
                  <button onClick={() => change_enemy_count(e.index, 1)} className="btn-secondary p-1 text-xs" style={{ minWidth: "28px" }} aria-label={t(`${NS}.selected.increase`)}>+</button>
                  <button onClick={() => remove_enemy(e.index)} className="btn-secondary p-1 text-xs" style={{ color: "var(--color-danger)" }} aria-label={t(`${NS}.selected.remove`)}>✕</button>
                </div>
              </div>
            ))}
          </div>
          
          <div className="flex justify-between text-sm mt-2">
            <span className="text-muted">{t(`${NS}.selected.xp_total`)}</span>
            <span className="font-mono tabular-nums">{total_xp()}</span>
          </div>
          
          {/* Medidor de dificultad oficial */}
          <div className="difficulty-meter" role="progressbar" aria-valuenow={0} aria-valuemin={0} aria-valuemax={3}>
            <div className="flex gap-1 mb-1">
              <div className="flex-1 h-2 rounded" style={{ background: "var(--color-secondary)" }}></div>
              <div className="flex-1 h-2 rounded" style={{ background: "var(--color-warning)" }}></div>
              <div className="flex-1 h-2 rounded" style={{ background: "var(--color-danger)" }}></div>
            </div>
            <span className="text-xs text-muted">{t(`${NS}.difficulty.label`)}: {difficulty_official()}</span>
          </div>
          
          {/* Controles legendarios si hay monstruos que los usan */}
          {enemies.some(e => e.legendary || e.lair) && (
            <div className="mt-2 pt-2 border-t space-y-2" style={{ borderColor: "var(--color-border)" }}>
              <h4 className="text-sm font-medium">{t(`${NS}.legendary_controls.title`)}</h4>
              <p className="text-xs text-muted">{t(`${NS}.legendary_controls.help`)}</p>
            </div>
          )}
        </div>
      )}
    </div>
  );
}