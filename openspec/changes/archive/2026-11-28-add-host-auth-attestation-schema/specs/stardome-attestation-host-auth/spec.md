# stardome-attestation-host-auth Specification

## ADDED Requirements

### Requirement: The attestation request schema SHALL carry an optional host-auth proof

`stardome_attestation_request_schema_v2.1.0.cddl` SHALL add two optional keys
to the v2.0.0 request: `? 9: bstr` (`host_auth_proof`) and `? 10: uint`
(`host_auth_type`). The addition SHALL be purely additive — no v2.0.0 key
changed, renumbered, or removed — so every v2.0.0 request keeps validating.

#### Scenario: v2.0.0 request still validates
- **WHEN** a request with no keys 9/10 is validated against v2.1.0
- **THEN** it validates (the new keys are optional)

#### Scenario: Proof-carrying request validates
- **WHEN** a request carries key 9 (`host_auth_proof`) and key 10
  (`host_auth_type` ∈ {1, 2})
- **THEN** it validates against v2.1.0

### Requirement: The attestation schema SHALL carry an optional host-auth verdict

`stardome_attestation_schema_v2.1.0.cddl` SHALL add one optional key to the
v2.0.1 attestation: `? 11: uint` (`host_auth_verdict`, 1 = `proved`,
2 = `legacy-absent`). The addition SHALL be purely additive. A refused request
produces no attestation, so no "refused" verdict value exists.

#### Scenario: v2.0.1 attestation still validates
- **WHEN** an attestation with no key 11 is validated against v2.1.0
- **THEN** it validates (the new key is optional)

#### Scenario: Verdict-carrying attestation validates
- **WHEN** an attestation carries key 11 ∈ {1, 2}
- **THEN** it validates against v2.1.0
