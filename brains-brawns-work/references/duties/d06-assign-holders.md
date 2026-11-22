# D6 Assign holders against their bars
Role: Process Owner   Station: Line   Trigger: Bindings ready; or a holder's re-test trigger fires; or the project moves to a line version that adds register fields (D18)
Inputs: role bars, the pack's `roles.yaml` and `evals/`, `registers/competence.yaml` ([competence-register](../../assets/contracts/competence-register.schema.json))
Outputs: `registers/competence.yaml` ([competence-register](../../assets/contracts/competence-register.schema.json))

```yaml
needs:
  - capability: eval-harness
    usage: "run the role's suite with fixed seeds"
    quality: [repeatability]
    when: agent
  - capability: record-store
    usage: "write the competence register"
    quality: [auditability]
  - capability: schema-validate
    usage: "check the register against its contract"
    quality: [correctness]
```

Only someone who meets the bar holds a role (I5).

## Steps

1. For each role, name a holder: a person, or an agent with its model and family.
2. Check the [independence rules](../charter.md#independence); a breach → pick another holder.
3. People: record the evidence the bar names. Agents: run the pack's eval suite; record pass rate, seeds and date.
4. Below the bar → refuse; try another holder (for an agent, the next model tier first). None left → exception (`holder-below-bar`).
5. Record the communication plan for each holder: `kind`, `reads` and `channel`. An agent reads `line`. A person reads `plain` unless they choose `line`. `channel` is where messages reach them: `chat`, `tracker-comment`, `pull-request`, or `other` with `channel_name`. Ask each person once, in plain words, with two defaults: plain words, and the channel they reached you on. Show them their own row as three lines, never the register: "Your jobs: <plain names of their roles>", "Words: everyday (or: the method's own names)", "Where: <channel, by its everyday name>", and ask them to reply yes or name the change.
6. Validate the register against its contract; refused → fix the entry it names and validate again.

## Done means

- Every role the project uses has one holder recorded as meeting its bar.
- No holder breaks an independence rule.
- Every holder, person or agent, has `kind`, `reads` and `channel`.
- The register passes its contract.

## Deviations from the standard job

- Never waives a bar for a project.
