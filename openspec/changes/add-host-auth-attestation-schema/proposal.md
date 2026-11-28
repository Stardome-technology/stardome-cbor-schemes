# Add host-auth attestation schema v2.1.0

> **Origin:** adeptus-v3 `impl-host-identity-attestation` (design D3/D4/D5,
> human rulings 2026-11-28). The module-side proof gate (adeptus-v3 task 3.2)
> and the enrolment-attestation verdict (task 3.3) require an external schema
> the module parser can be written against. This change adds it here, in the
> schema repo, so the module never invents a second source of truth.

## Why

The host-identity-attestation feature adds a per-request host-auth proof gate
to the Stardome attestation path. Two schema surfaces must exist before the
module parser can be written:

1. **Request schema v2.1.0** — the attestation request gains two optional keys
   carrying the host's proof of possession of the enrolment secret.
2. **Attestation schema v2.1.0** — the computed attestation gains an optional
   verdict field so verifiers can distinguish a *proved* caller from a
   *pre-upgrade* device.

Both are **purely additive** over v2.0.0/v2.0.1: no existing key is changed,
renumbered, or removed, so every v2.0.x request/attestation keeps validating.

## What Changes

- **New file** `stardome_attestation_request_schema_v2.1.0.cddl` — derived from
  v2.0.0, adding:
  - `? 9: bstr` — `host_auth_proof`
  - `? 10: uint` — `host_auth_type` (1 = `SHA256(challenge ‖ secret)`,
    2 = `HMAC-SHA256(K_host_auth, challenge ‖ epoch_hash ‖ shcap_policy_id)`)
- **New file** `stardome_attestation_schema_v2.1.0.cddl` — derived from
  v2.0.1, adding:
  - `? 11: uint` — `host_auth_verdict` (1 = `proved`, 2 = `legacy-absent`)
- **README** version table gains both rows.

## What this change does NOT do

- No change to any existing schema file (v2.0.0/v2.0.1 stay byte-identical).
- No SEAD schema change — the SEAD branches (`feat/token-signing-key`,
  `feat/add-attestation-tree-cid`) are independent; this change touches only
  the Stardome attestation request/attestation schemas.
- No module code — the adeptus-v3 parser follows in its own change once this
  merges and the submodule pin advances.

## Impact

- `stardome-cbor-schemes` only. Additive; no consumer breaks.
- Unblocks adeptus-v3 `impl-host-identity-attestation` task 3.1 (schema intake)
  and, transitively, tasks 3.2–4.5.
