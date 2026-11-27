"""Subclases del Pícaro (PHB 2024): paquete vacío, listo para crecer.

No hay subclases implementadas. Para añadir una:

1. Crea ``<nombre>.py`` con ``<Nombre>Features`` (subclase de
   ``RogueFeatures``) y ``apply_<nombre>(pj, level=None, **kwargs)``.
2. Declara ``SubclassDef(name="<Nombre>", class_name="rogue",
   min_level=3, apply=apply_<nombre>)`` en el registro de
   ``rules/classes/rogue/__init__.py``.
3. Reexporta desde este ``__init__`` y desde la fachada ``dnd_sim``.
4. Añade tests en ``tests/clases/rogue/`` y documenta la subclase en
   ``docs/clases/<nombre>.md``.

La receta completa, con el patrón de Arcane Trickster (lanzador como
Eldritch Knight), está en ``docs/clases/rogue.md``.
"""
from __future__ import annotations

__all__: list[str] = []
