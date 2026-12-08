import json
data = json.load(open('cache/classes/wizard.json'))
results = [s for s in data.get('results', []) if s['index'] in ('magic-missile', 'magic-weapon')]
for s in results:
    print(f"{s['index']}: level={s['level']}")