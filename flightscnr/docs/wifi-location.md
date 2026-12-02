# Automatic Wi-Fi location

Choose **Settings > Options > Location source > Wi-Fi automatic** on the device, or use **Radar > Location source** in the portal. Manual is the default. No API key is required.

When automatic location is enabled, the display checks after startup, when its connected access point changes, and periodically (15 minutes) while running. A background worker handles scans and network requests; the sweep and controls do not wait for them. **Locate now** in the portal requests an additional check, subject to a one-minute minimum interval and provider rate limits.

The tracker sends up to ten nearby Wi-Fi network names, access point IDs and signal strengths to beaconDB's HTTPS geolocation endpoint. Hidden networks and names ending in `_nomap` are excluded. The tracker does not submit mapping measurements, Wi-Fi passwords, or flight data. No raw scan results are saved or written to logs.

If beaconDB cannot locate the networks, the tracker tries IP-API's free endpoint. That fallback uses unencrypted HTTP and the public IP address, so the portal labels its result as approximate and does not invent an accuracy radius. VPNs, mobile carriers and unmapped areas can produce locations far from the tracker. beaconDB itself is experimental; reported accuracy is an estimate, not a guarantee.

Manual coordinates and saved Home/favorite locations are retained separately from the latest automatic fix. Failed requests retain the previous valid location. Selecting Home, a favorite, or a manually saved map center cancels automatic updates. Switching the source to Manual restores the configured manual center; a device without a configured center remains unconfigured rather than treating `0,0` as a fix.

The existing `location.json` preference file stores mode and the last automatic fix, so normal preference backups include them. Old files containing only latitude/longitude continue to mean Manual. Changes to the effective center use the existing map, weather/timezone and flight-data refresh path; small positioning jitter does not constantly recenter the map.

The scanner uses NetworkManager (`nmcli`) with `iwlist` as a fallback. It shares the setup/join radio lock, does not disconnect Wi-Fi, and does not launch interactive sudo commands. Ethernet-connected devices can use the enabled Wi-Fi radio for observations. Automatic mode needs internet access; no requests or scans are scheduled in Manual mode.

Provider references:

- [beaconDB usage, API endpoint and experimental-service notice](https://beacondb.net/)
- [beaconDB privacy notice](https://beacondb.net/privacy/)
- [MLS/Ichnaea request format and hidden-network/_nomap restrictions](https://ichnaea.readthedocs.io/en/stable/api/geolocate.html)
- [IP-API JSON endpoint, HTTP-only free tier and rate limits](https://ip-api.com/docs/api:json)

FlightScnr_Pi is by [Yash Mulgaonkar](https://github.com/yashmulgaonkar/FlightScnr_Pi), licensed CC BY-NC-SA 4.0. Commercial use requires separate permission.
