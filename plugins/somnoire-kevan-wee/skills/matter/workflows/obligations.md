# Obligations

Outcome: a register of duties and dates that can be checked against the signed contract.

1. Confirm that the contract is the signed version and collect its amendments. Log `source-identified`.
2. Use **obligation-extraction**. Each entry needs its exact wording, the responsible party and the trigger.
3. Validate the register. Log `register-valid`.
4. Resolve dates with the tool and keep the derivation. Log `dates-computed`. An event that has not happened stays undated.
5. For each notice, check the method, address, deemed receipt and last safe sending day. Log `notice-dates-checked`.
6. Follow [hand-over](hand-over.md).

**Reply:** the next dates that need action, the register and calendar files, undated obligations and what triggers them, and ambiguous wording with the reading adopted.
