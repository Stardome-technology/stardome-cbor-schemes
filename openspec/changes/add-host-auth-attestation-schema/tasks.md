# Tasks — host-auth attestation schema v2.1.0

> **Repo:** stardome-cbor-schemes. **Risk:** LOW (additive schema, no code).
> **Base:** origin/main. **Branch:** feat/add-host-auth-attestation-schema.
> **Blocks:** adeptus-v3 `impl-host-identity-attestation` task 3.1.

## Phase 1 — request schema v2.1.0

- [x] 1.1 Create `stardome_attestation_request_schema_v2.1.0.cddl` derived from
  v2.0.0: add `? 9: bstr ; host_auth_proof` and `? 10: uint ; host_auth_type`
  (1 = SHA256(challenge‖secret), 2 = HMAC-SHA256(K_host_auth,
  challenge‖epoch_hash‖shcap_policy_id)); header comment states ADDITIVITY over
  v2.0.0 and that unknown `host_auth_type` values are refused module-side.
- [x] 1.2 Additivity proof: `git diff --no-index` v2.0.0 vs v2.1.0 shows only
  additions (no changed/removed line); a v2.0.0 request still validates under
  v2.1.0 (new keys optional). Evidence banked.

## Phase 2 — attestation schema v2.1.0

- [x] 2.1 Create `stardome_attestation_schema_v2.1.0.cddl` derived from v2.0.1:
  add `? 11: uint ; host_auth_verdict` (1 = proved, 2 = legacy-absent); header
  comment states ADDITIVITY over v2.0.1 and that a refused request produces no
  attestation (no "refused" verdict value).
- [x] 2.2 Additivity proof: `git diff --no-index` v2.0.1 vs v2.1.0 shows only
  additions; a v2.0.1 attestation still validates under v2.1.0. Evidence banked.

## Phase 3 — README + validation

- [x] 3.1 README version table gains both rows
  (`stardome_attestation_request_schema_v2.1.0 | 2.1.0 | ALL`,
  `stardome_attestation_schema_v2.1.0 | 2.1.0 | ALL`).
- [ ] 3.2 Quality Gate: `openspec validate add-host-auth-attestation-schema
  --strict` green; both new files parse as valid CDDL (if a CDDL checker is
  available in-repo; otherwise the additivity diff is the gate); no existing
  schema file modified (`git diff --stat origin/main` touches only the two new
  files + README + this change dir).
