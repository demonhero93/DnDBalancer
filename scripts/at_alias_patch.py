    # Alias para compatibilidad con tests existentes
    def modificar_salvacion(self, habilidad: Any, sujeto: Any,
                            ctx: Any = None) -> tuple[bool, bool, int]:
        """Alias legacy para magical_ambush_save."""
        rng = getattr(ctx, "rng", None)
        if rng is None:
            import random
            rng = random.Random(0)
        return self.magical_ambush_save(sujeto, ctx, rng)

    def trip_objetivos_adicionales(self, target: Any,
                                    ctx: Any = None) -> list:
        """Alias legacy para versatile_trickster_extra_target."""
        rng = getattr(ctx, "rng", None)
        if rng is None:
            import random
            rng = random.Random(0)
        return self.versatile_trickster_extra_target(target, ctx, rng)

    def spell_thief_intercept(self, source: Any, effect: Any,
                              ctx: Any, rng: Any = None) -> bool:
        """Alias legacy para spell_thief_intercept con rng opcional."""
        if rng is None:
            import random
            rng = random.Random(0)
        return self.spell_thief_intercept(source, effect, ctx, rng)
