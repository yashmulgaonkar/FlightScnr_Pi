# Automatic Wi-Fi location

Choose **Settings > Options > Location source > Wi-Fi automatic** on the device, or use **Radar > Location source** in the portal. Manual is the default. No API key is required. On the device, enabling automatic mode requires confirming a short notice describing the data sent and the HTTP fallback; Cancel leaves the source unchanged.

When automatic location is enabled, the display checks after startup, when its connected access point changes, and periodically (15 minutes) while running. A background worker handles scans and network requests; the sweep and controls do not wait for them. **Locate now** in the portal requests an additional check, subject to a one-minute minimum interval and provider rate limits.

The tracker sends up to ten nearby Wi-Fi network names, access point IDs and signal strengths to beaconDB's HTTPS geolocation endpoint. The connected router/hotspot and every other access point with the same network name (other radios, mesh nodes), hidden networks and names ending in `_nomap` are excluded. Legacy scanning fails closed if the connected access point or its network name cannot be identified. Network names are required: beaconDB matches the observed MAC and SSID together, so a MAC-only request is not an equivalent privacy mitigation. The tracker does not submit mapping measurements, Wi-Fi passwords, or flight data. No raw scan results are saved or written to logs.

If beaconDB cannot locate the networks and there is no valid Wi-Fi fix less than 6 hours old, the tracker tries IP-API's free endpoint. A failed lookup keeps a Wi-Fi fix under 6 hours old (shown as the last known location) rather than replacing it with an IP estimate. Wi-Fi fixes reporting more than 50 km of uncertainty are ignored. That fallback uses unencrypted HTTP and the public IP address, so the portal labels its result as approximate and does not invent an accuracy radius. VPNs, mobile carriers and unmapped areas can produce locations far from the tracker. beaconDB itself is experimental; reported accuracy is an estimate, not a guarantee.

Manual coordinates and saved Home/favorite locations are retained separately from the latest automatic fix. Failed requests retain the previous valid location. Selecting Home, a favorite, or a manually saved map center cancels automatic updates. Switching the source to Manual restores the configured manual center; a device without a configured center remains unconfigured rather than treating `0,0` as a fix.

The existing `location.json` preference file stores mode and the last automatic fix, rounded to four decimal places (roughly 11 metres in latitude). Settings exports omit the automatic fix, its timestamp and transient lookup metadata. Both exports and imports use Manual mode so restoring settings requires fresh opt-in; older backups cannot silently restore automatic mode or cached observations. Saved manual coordinates retain their chosen precision. Old files containing only latitude/longitude continue to mean Manual. Changes to the effective center use the existing map, weather/timezone and flight-data refresh path; moves smaller than the reported position uncertainty (between 100 m and 1 km) are ignored so jitter does not constantly recenter the map and spend map, weather and flight-data requests.

The scanner uses NetworkManager (`nmcli`) with `iwlist` as a fallback. It shares the setup/join radio lock, does not disconnect Wi-Fi, and does not launch interactive sudo commands. Ethernet-connected devices can use the enabled Wi-Fi radio for observations. Automatic mode needs internet access; no requests or scans are scheduled in Manual mode.

## Travelling with a phone hotspot

A phone hotspot supplies internet, not the phone's GPS coordinates. The Pi scans surrounding stationary Wi-Fi networks and excludes the connected hotspot. Its location can update on the normal 15-minute interval even while that hotspot remains connected, provided enough nearby mapped networks can be observed. **Locate now** can request an earlier check, subject to the one-minute minimum. This is intermittent estimation, not continuous vehicle tracking: sparse coverage, fast travel and mobile-carrier IP locations can leave it stale or inaccurate. For continuous positioning, a GPS receiver or a separate phone-location integration would be needed.

## Provider privacy

beaconDB's published notice states that HTTP access logs contain IP address, time, URL and User-Agent and are deleted after 28 days. It states that geolocation request-body identifiers and returned positions are not recorded. This is a provider policy, not a technical anonymity guarantee: the service still sees the public IP and request payload while processing the request. FlightScnr uses a shared application User-Agent, without a per-device identifier. Excluding the connected AP reduces linkability but cannot eliminate it.

Provider references:

- [beaconDB usage, API endpoint and experimental-service notice](https://beacondb.net/)
- [beaconDB privacy notice](https://beacondb.net/privacy/)
- [MLS/Ichnaea request format and hidden-network/_nomap restrictions](https://ichnaea.readthedocs.io/en/stable/api/geolocate.html)
- [IP-API JSON endpoint, HTTP-only free tier and rate limits](https://ip-api.com/docs/api:json)

FlightScnr_Pi is by [Yash Mulgaonkar](https://github.com/yashmulgaonkar/FlightScnr_Pi), licensed CC BY-NC-SA 4.0. Commercial use requires separate permission.
