# D37 Release a new line version
Role: Process Owner   Station: Line   Trigger: Signed actions waiting for a release
Inputs: signed actions, `line.yaml`
Outputs: a new line version

```yaml
needs:
  - capability: record-store
    usage: "release"
    quality: [integrity]
  - capability: render
    usage: "the charter and line map"
    quality: [determinism]
```

The line changes only in versioned releases, so a running project is never changed under it.

## Steps

1. Apply the signed changes to `line.yaml`, profiles, bars or templates.
2. Run `scripts/render.py line` and `scripts/render.py line --check`; both clean.
3. Bump `version` (semver: a new duty, status or contract field is minor; a removed one is major). Projects pick it up at D18.
4. The page for people and the rules for messages to people aren't pinned: they change no project record, so they apply to every project at once. New fields in a project's records, such as the competence register's, still wait for its next D18.

## Done means

- `render.py line --check` passes.
- The version is bumped and the change listed.

## Deviations from the standard job

- Releases only signed changes.
