# Evidence — task 3.2 Quality Gate

Branch tip under gate: `feat/add-host-auth-attestation-schema` @ b3c5ce2
(plus this tick commit). Reproduced 2026-11-28 on the bench clone
`/home/bd/projects/stardome-cbor-schemes`.

## 1. `openspec validate add-host-auth-attestation-schema --strict` — GREEN

Tool: `@fission-ai/openspec@2.2.0` (`~/.npm-global/bin/openspec`, `OPENSPEC_TELEMETRY=0`).

```
$ openspec validate add-host-auth-attestation-schema --strict
Change 'add-host-auth-attestation-schema' is valid
VALIDATE_EXIT=0
```

`--strict` exits nonzero on warnings as well as errors; exit 0 means zero
warnings, zero errors.

## 2. CDDL validity of both new files — GREEN

Checker available in-repo environment: `cddl 0.10.7` (`~/.cargo/bin/cddl`,
RFC 8610 conformance checker).

```
$ cddl compile-cddl --cddl stardome_attestation_request_schema_v2.1.0.cddl
[INFO] stardome_attestation_request_schema_v2.1.0.cddl is conformant
$ cddl compile-cddl --cddl stardome_attestation_schema_v2.1.0.cddl
[INFO] stardome_attestation_schema_v2.1.0.cddl is conformant
```

Both exit code 0. (The additivity diff gate from 1.2/2.2 remains banked in
`additivity-1.2.md` / `additivity-2.2.md` alongside machine validation.)

## 3. No existing schema file modified — GREEN

```
$ git diff --name-status origin/main...HEAD
M	README.md
A	openspec/changes/add-host-auth-attestation-schema/design.md
A	openspec/changes/add-host-auth-attestation-schema/evidence/additivity-1.2-mkreq.py
A	openspec/changes/add-host-auth-attestation-schema/evidence/additivity-1.2.md
A	openspec/changes/add-host-auth-attestation-schema/evidence/additivity-2.2-mkatt.py
A	openspec/changes/add-host-auth-attestation-schema/evidence/additivity-2.2.md
A	openspec/changes/add-host-auth-attestation-schema/proposal.md
A	openspec/changes/add-host-auth-attestation-schema/specs/stardome-attestation-host-auth/spec.md
A	openspec/changes/add-host-auth-attestation-schema/tasks.md
A	stardome_attestation_request_schema_v2.1.0.cddl
A	stardome_attestation_schema_v2.1.0.cddl
```

Diff touches exactly: the two new `.cddl` files (A), README.md (M, two
version-table rows), and this change dir. No pre-existing schema file is
modified. (This evidence file itself lands under the change dir, same
allow-list.)

## Verdict

All three clauses of tasks.md item 3.2 pass. No schema edits were made to
force the gate.
