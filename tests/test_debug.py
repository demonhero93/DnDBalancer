import sys
import os
sys.path.insert(0, 'C:/Users/Jose Maria/Desktop/DnDBalancer')
os.chdir('C:/Users/Jose Maria/Desktop/DnDBalancer')

from tests.helpers import pj, contexto as ctx
from dnd_sim import apply_fighter, apply_eldritch_knight, load_monster
from tests.clases.fighter.test_eldritch_knight import _lista
import random

ek = pj()
apply_fighter(ek, level=7, skills=['athletics'])
apply_eldritch_knight(ek, level=7, lista=_lista(), cantrips=['fire-bolt'], spells=['magic-missile'])

victima = load_monster('orco')
victima.max_hp = 100
victima.hp = 100

rng = random.Random(1)
context = ctx(ek, [victima], rng=rng)

print('EK traits:', [type(t).__name__ for t in ek.traits])

# Check if EK has the hook
for t in ek.traits:
    if hasattr(t, 'modify_multiattack_options'):
        print(f'Found modify_multiattack_options in {type(t).__name__}')

# Get the multiattack action
multi = next(a for a in ek.actions if isinstance(a, MultiattackAction))
print('MultiattackAction found:', multi)

# Set up context
from dnd_sim.model.actions import MultiattackAction

# Set up context
context.in_attack_action = True
context.restantes = 2

# Call modify_multiattack_options directly
for t in ek.traits:
    if hasattr(t, 'modify_multiattack_options'):
        print('Calling modify_multiattack_options...')
        nuevo = t.modify_multiattack_options(context, context.rng)
        print(f'Hook returned: {type(nuevo)} len={len(nuevo) if nuevo else None}')
        if nuevo:
            for e in nuevo:
                print(f'  - {getattr(e, "attack_name", "N/A")} (is_action={getattr(e, "is_action", False)})')

print('Test completed successfully')