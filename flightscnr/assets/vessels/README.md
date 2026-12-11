# Vessel type icons

Side-on silhouettes shown on the vessel card when no photo is available.

- Format: PNG (JPG/WebP also work; SVG is not supported). Transparent background, or dark artwork on a plain light background (converted automatically)
- Side view, bow pointing right, waterline near the bottom
- One flat colour; the app tints it. Extra files are ignored unless a kind uses them.
- `service` falls back to `coastguard.png`; `law` (type 55) uses `coastguard.png`
- File name = kind, e.g. `tug.png`

| File name   | AIS ship type codes |
|-------------|---------------------|
| cargo       | 70-79 |
| tanker      | 80-89 |
| passenger   | 60-69 |
| highspeed   | 40-49 |
| fishing     | 30 |
| sailing     | 36, 37 |
| tug         | 31, 32, 52 |
| service     | 50, 51, 53-59 |
| generic     | everything else |

Optional extras: pilot (50), sar (51), law (55), dredger (33), diving (34), military (35).
