# Aircraft radar icons

A subset of the icons in `icons/` are from the [adsb-tracker](https://github.com/jiang-yi/adsb-tracker/tree/master/public/assets/icons) project by jiang-yi.

I have created the rest in Inkscape.

Type-code mapping is defined in `icons/aircraft-icons.json` in that repository.

# Military callsigns

`military-callsigns.json` is compiled from five lists:

- [Military Radio Callsign List](https://henney.com/chm/callsign.htm) (as of 31 December 2024), compiled by Ron, with contributions credited on that page.
- Military Callsign List (as of 31 December 2025), compiled by Ron, the newest edition of the same list. Only entries missing from the 2024 edition are included (`source: mcl2025`).
- [Military Callsign List](https://nato.radioscanner.ru/files/article145/mcl_201609.pdf) (as of September 2016), an earlier edition of the same list. Only entries missing from both the 2024 and 2025 editions are included (`source: mcl2016`); some describe units that have since moved or retired aircraft.
- My Personal UK Military Callsign List (printed 15 November 2016) by the EGXWinfo Group (www.egxwinfogroup.co.uk, @EGXWinfo). UK-based RAF, Army Air Corps and USAF aircraft with base, unit and transponder prefix (`source: egxwinfo2016`). Civil traffic in that list (airlines, air ambulance, police, museum and private aircraft) is left out.
- A DCS World community forum post listing military callsigns seen on flight trackers in Europe, the Mediterranean and the Middle East in 2022-2023.

The `kind` and `aircraft` fields for the first three lists were extracted automatically from their descriptions and may contain errors.
