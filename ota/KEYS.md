# VELIX OTA signing keys

- `velix-rel-3` — active release key (h86+)
- `velix-rel-1` — overlap key (rotation)
- `velix-rel-2` — overlap key (rotation)

`ota/latest.json` names the signing key in `keyid`. All keys ship during the
rotation window; remove a retired key only after the new manifest has been
published and verified on the overlap release.
