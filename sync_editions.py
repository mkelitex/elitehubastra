"""Regenerate the standalone CSP scripts from the street edition."""
from pathlib import Path

root = Path(__file__).resolve().parent
source = (root / 'elite_hud').read_text(encoding='utf-8')
flag = "local HUD_EDITION = 'street'"
if source.count(flag) != 1:
    raise ValueError('Expected exactly one street edition selector')
for name in ('cutup', 'drift', 'public'):
    output = source.replace(flag, f"local HUD_EDITION = '{name}'")
    (root / ('elite_hud_' + name)).write_bytes(output.encode('utf-8'))
