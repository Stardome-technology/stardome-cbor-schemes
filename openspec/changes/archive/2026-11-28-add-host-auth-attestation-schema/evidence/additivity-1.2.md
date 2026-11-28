# Evidence — Task 1.2: additivity proof, request schema v2.0.0 → v2.1.0

Date: 2026-11-28. Branch: `feat/add-host-auth-attestation-schema` (base tip `4e48316`).
Command: `git diff --no-index stardome_attestation_request_schema_v2.0.0.cddl stardome_attestation_request_schema_v2.1.0.cddl`

## 1. The diff (verbatim)

```diff
diff --git a/stardome_attestation_request_schema_v2.0.0.cddl b/stardome_attestation_request_schema_v2.1.0.cddl
index c92290c..39b7c01 100644
--- a/stardome_attestation_request_schema_v2.0.0.cddl
+++ b/stardome_attestation_request_schema_v2.1.0.cddl
@@ -1,7 +1,12 @@
 ; Payload Schema for the FLAG_STARDOME_ATTESTATION Stardome attestation request
-; Version 2.0.0
+; Version 2.1.0
 ; This schema defines the CBOR structure of the request payload sent by the host device to the Stardome modules
 ; to request a Stardome attestation.
+;
+; ADDITIVITY over v2.0.0: this version adds two OPTIONAL keys (9 host_auth_proof,
+; 10 host_auth_type). No v2.0.0 key is changed, renumbered, or removed, so every
+; v2.0.0 request keeps validating under this schema. Verifiers MUST NOT reject a
+; request on the version bump alone.
 
 ; -----------------------------------------------------------------------------
 ; 1. Payload structure
@@ -16,6 +21,8 @@ stardome_attestation_request = {
   6: bstr,    \t; stardome_chain_data
   7: bool,      ; with_leaf_hashes
   ? 8: uint,    ; host_time_claim
+  ? 9: bstr,    ; host_auth_proof
+  ? 10: uint,   ; host_auth_type
 }
 
 ; where:
@@ -39,3 +46,18 @@ stardome_attestation_request = {
 ; module to cross-check against its own RTC; the module does not alter the claimed value and echoes it
 ; verbatim as the host_time_claim (key 17) of the Stardome attestation when present; its absence means
 ; the integrator supplies no host time (the no_host_time case).
+;
+; host_auth_proof is the optional host proof of possession of the enrolment secret, provided as raw bytes.
+; Its construction is selected by host_auth_type:
+;   type 1: SHA256(challenge || secret)
+;   type 2: HMAC-SHA256(K_host_auth, challenge || epoch_hash || shcap_policy_id)
+; The challenge is obtained from the module via HOST_CHALLENGE_GET (0x4E) and is consumed on presentation
+; of this request regardless of the proof outcome.
+;
+; host_auth_type is the optional selector for the host_auth_proof construction (raw uint). The semantic
+; domain is {1, 2}; any other value MUST be refused by the module (a schema cannot express a two-value
+; enum without breaking forward-compatibility, so the refusal is a module-side rule).
+;
+; Presence rules (module-side): both keys absent on a module WITH K_host_auth -> refusal
+; (ADS_ERROR_HOST_AUTH_REQUIRED); both keys absent on a legacy module (no K_host_auth) -> accepted with
+; host_auth_verdict = legacy-absent; host_auth_proof present without host_auth_type (or vice versa) -> refusal.
```

## 2. Additivity analysis

`git diff --no-index -U0` removed-line audit: the ONLY removed line in the whole
diff is the version-stamp comment `; Version 2.0.0` → `; Version 2.1.0`. That is
the version stamp itself (a comment), not a schema element. Every other hunk is
pure addition:

- ADDITIVITY header block (comment only),
- two new OPTIONAL keys in the `stardome_attestation_request` map:
  `? 9: bstr ; host_auth_proof` and `? 10: uint ; host_auth_type`,
- trailing documentation comments for the new keys and module-side refusal rules.

No v2.0.0 CDDL production line is changed, renumbered, or removed.

## 3. Machine validation (cddl-rs)

Both schemas compile as conformant CDDL (`cddl compile-cddl --cddl <file>`,
cddl-rs installed via `cargo install cddl --locked`):

```
[INFO] stardome_attestation_request_schema_v2.0.0.cddl is conformant
[INFO] stardome_attestation_request_schema_v2.1.0.cddl is conformant
```

Two concrete v2.0.0 request payloads were hand-encoded in CBOR (pure-python
encoder, no cbor2 dependency):

- `req_v200_min.cbor` — map with keys 1..7 (epoch 15-byte bstr,
  previous_mark_w_hash 32-byte bstr, nonce 16-byte bstr, shcap_policy_id 8-byte
  bstr, source_data array of 2 bstr, stardome_chain_data 32-byte bstr,
  with_leaf_hashes true), no key 8;
- `req_v200_t8.cbor` — same plus `8: 1764000000` (host_time_claim).

Validation results (`cddl validate --cddl <schema> --cbor <sample>`):

```
Root type for validation: stardome_attestation_request
req_v200_min.cbor  vs v2.0.0: successful
req_v200_t8.cbor   vs v2.0.0: successful
req_v200_min.cbor  vs v2.1.0: successful   <-- v2.0.0 request validates under v2.1.0
req_v200_t8.cbor   vs v2.1.0: successful   <-- v2.0.0 request validates under v2.1.0
```

Conclusion: v2.0.0 requests (with and without the optional key 8) keep
validating under v2.1.0 because keys 9/10 are optional and no v2.0.0 key was
touched. Acceptance criteria for 1.2 met.
