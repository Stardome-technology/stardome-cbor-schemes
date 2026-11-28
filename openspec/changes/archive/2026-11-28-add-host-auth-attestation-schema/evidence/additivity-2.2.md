# Evidence — Task 2.2: additivity proof, attestation schema v2.0.1 → v2.1.0

Date: 2026-11-28. Branch: `feat/add-host-auth-attestation-schema` (base tip `2cde26b`).
Command: `git diff --no-index stardome_attestation_schema_v2.0.1.cddl stardome_attestation_schema_v2.1.0.cddl`

## 1. The diff (verbatim)

```diff
diff --git a/stardome_attestation_schema_v2.0.1.cddl b/stardome_attestation_schema_v2.1.0.cddl
index b58d860..068433d 100644
--- a/stardome_attestation_schema_v2.0.1.cddl
+++ b/stardome_attestation_schema_v2.1.0.cddl
@@ -1,6 +1,11 @@
 ; Schema for the Stardome attestation
-; Version 2.0.0
+; Version 2.1.0
 ; This schema defines the CBOR structure of the Stardome attestation computed by a third-party software process that adopts the Stardome digital signature technology
+;
+; ADDITIVITY over v2.0.1: this version adds one OPTIONAL key (11 host_auth_verdict).
+; No v2.0.1 key is changed, renumbered, or removed, so every v2.0.1 attestation
+; keeps validating under this schema. Verifiers MUST NOT reject an attestation on
+; the version bump alone.
 
 ; -----------------------------------------------------------------------------
 ; 2. Stardome attestation computed by third-party software
@@ -17,6 +22,7 @@ stardome_attestation = {
   ? 8: bstr,          	; nonce
   ? 9: [+ bstr ],	  	; leaf_hashes
   ? 10: bstr,         ; stardome_chain_data
+  ? 11: uint,         ; host_auth_verdict
 }
 
 ; where:
@@ -42,4 +48,9 @@ stardome_attestation = {
 ; stardome_chain_data is the hash linkage to another Stardome attestation (Stardome Chain of Custody)
 
 
-For the stardome_attestation_tree_schema_definition schema reder to the stardome_attestation_tree_schema_definition_v2.0.1.cddl document.
\ No newline at end of file
+; host_auth_verdict is the optional host-auth verdict (raw uint): 1 = proved (a valid host_auth_proof was
+; presented with the request), 2 = legacy-absent (a pre-upgrade device with no K_host_auth). A refused
+; request produces no attestation at all, so there is no "refused" verdict value; the field is present
+; only on attestations that were produced.
+
+; For the stardome_attestation_tree_schema_definition schema refer to the stardome_attestation_tree_schema_v2.0.1.cddl document.
\ No newline at end of file
```

## 2. Additivity analysis (scoped to CDDL productions)

`git diff --no-index -U0` removed-line audit: the diff contains exactly TWO
removed lines, and BOTH are comments, not CDDL productions:

1. `; Version 2.0.0` → `; Version 2.1.0` — the version stamp comment (v2.0.1
   itself carried the stale `2.0.0` stamp; repaired as part of the bump).
2. The trailing prose line `For the stardome_attestation_tree_schema_definition
   schema reder to ...` → its commented, typo-fixed form
   `; For the ... refer to the stardome_attestation_tree_schema_v2.0.1.cddl
   document.` — v2.0.1 shipped this line UNCOMMENTED, which makes v2.0.1 fail
   RFC-8610 CDDL parsing (pre-existing defect, inherited from v2.0.0); v2.1.0
   repairs it by turning it into a comment. This is a comment-only repair: no
   schema element is involved.

Every other hunk is pure addition:

- ADDITIVITY header block (comment only),
- the sole added CDDL production line in the `stardome_attestation` map:
  `? 11: uint ; host_auth_verdict` (1 = proved, 2 = legacy-absent),
- trailing documentation comment for the new key.

No v2.0.1 CDDL production line is changed, renumbered, or removed. Scoped to
CDDL productions, the diff is additions-only.

## 3. Machine validation (cddl-rs)

Schema conformance (`cddl compile-cddl --cddl <file>`, cddl-rs via
`cargo install cddl --locked`):

```
[INFO] stardome_attestation_schema_v2.1.0.cddl is conformant
```

v2.0.1 does NOT compile (`At line 45, column 5: Expected type assignment ...`)
— this is the pre-existing uncommented prose line documented above, NOT
introduced by this change; it is exactly the defect the v2.1.0 comment repair
fixes.

Two concrete v2.0.1 attestation payloads were hand-encoded in CBOR
(pure-python encoder `additivity-2.2-mkatt.py`, no cbor2 dependency):

- `att_v201_min.cbor` — map with keys 1..7 only (ext_id 16-byte bstr,
  xmss_pk 32-byte bstr, tree schema def 8-byte bstr, merkle_root 32-byte bstr,
  xmss_sig 40-byte bstr, previous_att 32-byte bstr, counter 1764000000);
- `att_v201_full.cbor` — same plus all three optional v2.0.1 keys:
  `8: nonce (16-byte bstr)`, `9: leaf_hashes (array of 2 bstr)`,
  `10: stardome_chain_data (32-byte bstr)`.

Validation results (`cddl validate --cddl <schema> --cbor <sample>`):

```
Root type for validation: stardome_attestation
att_v201_min.cbor  vs v2.1.0: successful   <-- v2.0.1 attestation validates under v2.1.0
att_v201_full.cbor vs v2.1.0: successful   <-- v2.0.1 attestation validates under v2.1.0
```

(v2.0.1 itself cannot be used as a validation schema because it does not parse;
the v2.1.0 schema is the first parse-clean revision of this document.)

Conclusion: v2.0.1 attestations (minimal keys 1–7 and full keys 1–10) keep
validating under v2.1.0 because key 11 is optional and no v2.0.1 key was
touched. Acceptance criteria for 2.2 met.
