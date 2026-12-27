# Stardome digital signature schemas

## Schema

Naming conventions:
```
stardome_<..>_schema_vXX.XX.XX
                     |
                     semantic versioning 
```
### Legacy
```
stardome_<..>_scheme_vXX.XX.XX_Y
                     |         |
                     semantic versioning
                               |
                               0 for Stardome SGE (ground) modules
                               1 for Stardome SSP (satellite) modules 
```

## Versions
| Filename | Version | Stardome module |
|----------|:-------:|----------------:|
| sead_v1.1.2 | 1.1.2 | ALL |
| sead_v1.2.0 | 1.2.0 | ALL |
| sead_v1.3.0 | 1.3.0 | ALL |
| sead_v1.4.0 | 1.4.0 | ALL |
| sead_v1.5.0 | 1.5.0 | ALL |
| stardome-merkle-tree | n/a | ALL |
| stardome_attestation_request_schema_v2.0.0 | 2.0.0 | ALL |
| stardome_attestation_request_schema_v2.1.0 | 2.1.0 | ALL |
| stardome_attestation_scheme_v1.0.0_0 | 1.0.0 | SGE |
| stardome_attestation_scheme_v1.0.0_1 | 1.0.0 | SSP |
| stardome_attestation_schema_v2.0.0 | 2.0.0 | ALL |
| stardome_attestation_schema_v2.0.1 | 2.0.1 | ALL |
| stardome_attestation_schema_v2.1.0 | 2.1.0 | ALL |
| stardome_attestation_tree_scheme_v1.0.0_0 | 1.0.0 | SGE |
| stardome_attestation_tree_scheme_v1.0.0_1 | 1.0.0 | SSP |
| stardome_attestation_tree_schema_v2.0.0 | 2.0.0 | ALL |
| stardome_attestation_tree_schema_v2.0.1 | 2.0.1 | ALL |
| stardome_epoch_schema_v2.0.0 | 2.0.0 | ALL |
| stardome_host_id_response_scheme_v1.0.0_0 | 1.0.0 | SGE |
| stardome_host_id_response_scheme_v1.0.0_1 | 1.0.0 | SSP |
| stardome_host_id_response_schema_v2.0.0 | 2.0.0 | ALL |
| stardome_proof_request_scheme_v1.0.0_0 | 1.0.0 | ALL |
| stardome_proof_request_schema_v2.0.0 | 2.0.0 | ALL |
| stardome_sign_request_scheme_v1.0.0_0 | 1.0.0 | SGE |
| stardome_sign_request_scheme_v1.0.0_1 | 1.0.0 | SSP |

## Identity OID → scheme mapping (pk prefix)

Every Stardome XMSS public key carries a 4-byte big-endian **identity OID**
prefix identifying its scheme class. Third-party verifiers of software-signed
attestations need exactly this one row:

| Identity OID | Scheme | Attestation schema | Class |
|:----------:|--------|:----------------:|-------|
| `0x0000F001` | `XMSS-SHAKE256_20_256` (crypto OID `0x12`) | `stardome_attestation_schema_v2.0.1` | software signer |

The crypto parameters resolve through the scheme registry (`crypto_oid`):
the identity OID `0xF001` selects the single-tree `XMSS-SHAKE256_20_256`
parameter set (`0x12`). Hardware classes for completeness: `0x00000005`
(XMSSMT-SHA2_40/8_256, schemas 1.0.0_x) and `0x0000002d` (reserved, schema
2.0.0). A verifier MUST enforce the (identity OID × schema) pairing — a
software-class key signs only 2.0.1 and vice versa.

## SEAD authorization validity (`not_before` / `not_after`)

In the SEAD DAG schemas (`sead_v1.1.2` / `v1.2.0` / `v1.3.0`) the `not_before` / `not_after`
fields are the **overall validity window** of an org key or an edge authorization:

- `org_genesis_body.not_before` / `.not_after` bound the validity of the **org writer key**
  (when it may sign org-level events such as `edge_authorization`).
- `edge_authorization_body.not_before` / `.not_after` bound the window during which the org
  authorizes **that edge key** to act (commit `edge_commit` / `edge_batch_head` under the org).

They are **NOT** a window within which a single one-off action must be performed. A verifier
treats the key as authorized only while `now` is inside `[not_before, not_after]`. **After
`not_after` elapses, the key is no longer authorized and verifiers reject new events from it**
(e.g. sead-core returns `ERR_EDGE_NOT_AUTHORIZED: no active edge authorization`). `not_after`
of `0` means *no expiry*.

Practical implication: a cluster enrolled with a bounded `not_after` must be **re-enrolled**
(fresh `org_genesis` + `edge_authorization`, or an extended `not_after`) once the window passes,
or no new commits from those keys will be accepted.

## Encoding notes (CBOR)

The on-device firmware is resource-constrained, so some request handlers use a lightweight CBOR parser that supports the schema-defined subset. In particular, `stardome_proof_request_scheme_v1.0.0_*.cddl` and `stardome_proof_request_schema_v2.0.0.cddl` requests should use **definite-length** CBOR containers (no indefinite-length arrays/maps/strings). Python `cbor2` emits definite-length CBOR by default.

## Git workflow
This repository is a fork consumed as a submodule: development integrates into the
`stardome-stripped*` branch, never into the inherited upstream `main`/`master`.
The authoritative rules for contributors and agents are in the `## Git workflow`
section of [AGENTS.md](AGENTS.md).
