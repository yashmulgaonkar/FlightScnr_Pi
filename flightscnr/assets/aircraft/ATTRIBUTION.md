# Aircraft radar icons

A subset of the icons in `icons/` are from the [adsb-tracker](https://github.com/jiang-yi/adsb-tracker/tree/master/public/assets/icons) project by jiang-yi.

I have created the rest in Inkscape.

Type-code mapping is defined in `icons/aircraft-icons.json` in that repository.

# Military callsigns

`military-callsigns.json` is built from the callsign families in the [War Watch Intel](https://www.warwatchintel.com) [Intel Codex](https://www.warwatchintel.com/codex?domain=mil&group=callsigns) by `scripts/callsigns/` (retrieval date in the file's `source` block). War Watch Intel's own aircraft data comes from adsb.fi and adsb.lol (ODbL 1.0).

Families that are not in the file are looked up live on the codex by `flightscnr/utilities/military_callsigns.py` and stored on the device in `FLIGHTSCNR_DATA_DIR/military_callsigns_learned.json` (turn this off with `MILITARY_CALLSIGN_LIVE_LOOKUP=False`).

`military-callsign-units.json` is built by `scripts/callsigns/build_units.py` from the [Military Radio Callsign List](https://henney.com/chm/callsign.htm) (as of 31 December 2024), compiled by Ron, with contributions credited on that page. Only entries that name an aircraft type are kept; the app shows a unit only when its aircraft matches the type an ADS-B target reports. The aircraft designators were extracted automatically from the list's descriptions.

War Watch Intel publishes its content for educational and entertainment purposes. Callsign families are reused and change over time, so a match is a hint, not proof.
