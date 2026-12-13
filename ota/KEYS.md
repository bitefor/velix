# VELIX OTA signing keys

- `velix-rel-1` — active release key
- `velix-rel-2` — overlap key for rotation

`ota/latest.json` names the signing key in `keyid`. Both public keys ship in the firmware. Rotation: add the new public key in a firmware release first, publish a manifest signed by the new key, keep the old key for one overlap release, then remove it.
