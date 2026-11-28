# Design — host-auth attestation schema v2.1.0

## D-A. Additivity contract (binding)

Both new schemas are **purely additive** over their predecessors. The
verification is `git diff --no-index` between the old and new file: every line
present in the old file MUST be present unchanged in the new file, and the only
additions are the new optional keys and their comments. No key is renumbered,
retyped, or removed. A v2.0.x request/attestation MUST keep validating under
the v2.1.0 schema (the new keys are optional).

## D-B. Request schema v2.1.0 (from v2.0.0)

Adds two optional keys to `stardome_attestation_request`:

```
? 9: bstr,   ; host_auth_proof
? 10: uint,  ; host_auth_type
```

- `host_auth_proof` — the host's proof of possession of the enrolment secret.
  For type 1 it is `SHA256(challenge ‖ secret)`; for type 2 it is
  `HMAC-SHA256(K_host_auth, challenge ‖ epoch_hash ‖ shcap_policy_id)`.
- `host_auth_type` — selects the construction. **Unknown values MUST be
  refused** by the module (the schema admits any uint; the semantic domain is
  {1, 2} and the module enforces it — a schema cannot express "enum of two"
  without breaking forward-compat, so the refusal is a module-side rule, stated
  here for the record).

Presence rules (module-side, restated for the schema reader):
- Both keys absent on a module WITH `K_host_auth` → refusal
  (`ADS_ERROR_HOST_AUTH_REQUIRED`).
- Both keys absent on a legacy module (no `K_host_auth`) → accepted, verdict
  `legacy-absent`.
- `host_auth_proof` present without `host_auth_type` (or vice versa) → refusal.

## D-C. Attestation schema v2.1.0 (from v2.0.1)

Adds one optional key to `stardome_attestation`:

```
? 11: uint,  ; host_auth_verdict
```

- `host_auth_verdict` — 1 = `proved` (a valid proof was presented), 2 =
  `legacy-absent` (a pre-upgrade device with no `K_host_auth`). A refused
  request produces **no attestation at all**, so there is no "refused" verdict
  value — the field is present only on attestations that were produced.

## D-D. Why a separate change (not folded into a SEAD change)

The SEAD branches in flight (`feat/token-signing-key`,
`feat/add-attestation-tree-cid`) touch `sead_v1.4.0.cddl` and the SEAD auth
token schema — a different schema family. The Stardome attestation
request/attestation schemas are consumed by the module's attestation path, not
the SEAD event path. Keeping this change separate keeps each MR single-purpose
and lets the module intake proceed without waiting on SEAD review.

## D-E. Open questions

None. The key numbers (9/10 request, 11 attestation) are the next free in each
map and are fixed by the adeptus-v3 design D5.
