from dnd_sim.data.class_spells import load_class_spell_list

wizard = load_class_spell_list('wizard', nivel_lanzador=17)
for s in wizard:
    lvl = int(getattr(s, "level", 0) or 0)
    if lvl in (6, 7, 8, 9):
        print(f"{s.index}: level={lvl}")