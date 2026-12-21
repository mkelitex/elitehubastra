# MkElite StreetLegends · Astra

Assetto Corsa online HUD for Custom Shaders Patch. This edition builds on [EliteHub](https://github.com/mkelitex/elitehub/tree/ae8dba333829d6550a33c3b4ca7db4545c3b4175) with live segmented gauges, graphite panels, a mint default finish and a tabbed setup window.

![Astra vector preview](preview.png)

The preview uses sample telemetry and substitute fonts. Layout and scale are adjustable in game.

## Five new cockpits

Press **J → Display → Cockpits** to switch instantly. Each cockpit saves its own position and size for the tachometer, boost gauge, speed and shift light. Use **Display → Layout** to move or resize the modules. The rest of the HUD keeps its familiar controls.

![Five Astra cockpit designs with identical sample data](cockpits.png)

| Cockpit | Instruments | Combo progress |
| --- | --- | --- |
| Orbit | Twin analog dials with live needles | Ring around the multiplier |
| Apex | Rising shift ladder and a large gear tile | Slanted segments |
| Pulse | Vertical RPM and boost towers | Mirrored bars |
| Arcade | Seven-segment speed digits and a pixel shift arrow | Block meter |
| Slipstream | Swept gauges flanking a central speed readout | Two expanding wings |

The comparison uses the same simulated readings and substitute fonts for all five designs. The shift cue is shown lit for illustration. In game, it follows the configured shift thresholds and visibility settings. Drift and traffic use the same designs with their own statistics. The new cockpit gauges draw directly in CSP without image downloads.

## Server setup

Use one HUD script per server. Replace the HUD URL in the existing CSP extra options and keep the server's other settings, including the leaderboard URL. Run on a test server before switching live traffic.

```ini
[SCRIPT_...]
SCRIPT = 'https://raw.githubusercontent.com/mkelitex/elitehubastra/refs/heads/main/elite_hud'
```

| Script | Edition |
| --- | --- |
| elite_hud | Street |
| elite_hud_drift | Drift |
| elite_hud_cutup | Traffic |
| elite_hud_public | Public drag |

The optional standalone street race script is `elite_streetrace`. The original starter model and animation require separate hosting. See [leaderboard setup](leaderboard/README.md) for the optional backend.

## Driver controls

Press **J** for settings, **H** to hide the HUD, **K** for drag timing and **L** to cycle available leaderboards. Existing bindings and saved themes still apply. Select **Display → Astra** for the new default look. Custom PNGs in the existing local skin folders still override their respective vector graphics.

- **Display** controls modules, finishes, shortcuts, opacity and layout editing.
- **Drift** controls scoring options, audio and clip diagnostics.
- **Traffic** controls cut up scoring and shows lane data.
- **Timing** controls leaderboards, speed units, drag rows and the shift zone.
- **Effects** controls shift audio, flames, walking and tyre dust.

## Development

Edit `elite_hud` and run `python3 sync_editions.py` to regenerate the three standalone server variants. Only the edition selector differs. Test with CSP in game to check DirectWrite font metrics, input and multiplayer timing.
