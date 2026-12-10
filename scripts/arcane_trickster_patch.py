    # --- Magical Ambush (9) ---
    def magical_ambush_save(self, target: Any, ctx: Any, rng: Any) -> tuple[bool, bool, int]:
        """Desventaja en salvación si caster es Invisible."""
        if ctx is None or target is None:
            return False, False, 0
        if getattr(ctx, "actor", None) is not self.owner:
            return False, False, 0
        if not self.magical_ambush:
            return False, False, 0
        if not self.owner.conditions.has(Condition.INVISIBLE):
            return False, False, 0
        return False, True, 0

    def modificar_salvacion(self, habilidad: Any, sujeto: Any,
                            ctx: Any = None) -> tuple[bool, bool, int]:
        """Magical Ambush (9): desventaja en salvación si el lanzador es Invisible.

        Delega al hook estándar magical_ambush_save.
        """
        return self.magical_ambush_save(sujeto, ctx, getattr(ctx, "rng", None))

    # --- Versatile Trickster (13) ---
    def versatile_trickster_extra_target(self, primary: Any, ctx: Any, rng: Any) -> list[Any]:
        """Objetivo adicional para Trip (Cunning Strike)."""
        if not self.versatile_trickster:
            return []
        if ctx is None or not hasattr(ctx, "combatants"):
            return []
        owner = self.owner
        candidatos = []
        for c in ctx.combatants:
            if c is owner or c is primary:
                continue
            if not getattr(c, "alive", True):
                continue
            if not getattr(c, "hostile", True):
                continue
            if _orden_tamano(c) > _orden_tamano("large"):
                continue
            candidatos.append(c)
        if not candidatos:
            return []
        if rng is None:
            return []
        elegido = pick(rng, candidatos)
        return [elegido]

    def trip_objetivos_adicionales(self, target: Any,
                                    ctx: Any = None) -> list:
        """Versatile Trickster (13): segundo objetivo para Trip.

        Delega al hook estándar versatile_trickster_extra_target.
        """
        return self.versatile_trickster_extra_target(target, ctx, getattr(ctx, "rng", None))