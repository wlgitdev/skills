# Diagrams

## Contents
- Phase map (dependencies)
- Journey (whole spec from the reader's side)
- Zoom (one per acceptance criterion that crosses lanes)
- Diagrams that render

All are Mermaid, written so the reader (the `accountable` person) is the main character and readable on a phone.

## Phase map

Put it directly under `## Plan at a glance`: one flowchart showing every phase and every `depends_on`, drawn top to bottom so it reads on a phone without sideways scrolling.

- **Nodes:** one per phase, with a short label: `P2 Orders API`.
- **Arrows** go from a phase to each phase that depends on it, so they point the way work flows.
- **Bands:** MVP phases sit in one subgraph, Refinement phases in another. The last MVP node is the end-to-end proof.
- **Benching:** a Refinement node with no outgoing arrow is safe to bench. Benched nodes are drawn dashed.
- **Matching:** every arrow matches a `depends_on` entry, and every `depends_on` entry has an arrow. A mismatch is a defect in the spec.

```mermaid
flowchart TD
  subgraph MVP["MVP: walking skeleton"]
    P1[P1 Host] --> P2[P2 Runtime + firewall] --> P3[P3 App deployed ✔ works end to end]
  end
  subgraph REF["Refinement: thickening"]
    P4[P4 Backups]
    P5[P5 Monitoring]
  end
  P3 --> P4
  P3 --> P5
  classDef mvp fill:#d6f5d6,stroke:#2e7d32
  classDef ref fill:#e3ecfa,stroke:#1565c0
  classDef benched stroke-dasharray:5 5,opacity:0.6
  class P1,P2,P3 mvp
  class P4,P5 ref
```

## Journey

Put one `journey` diagram under the phase map: the whole spec on one screen.
- **Sections** are phases.
- **Tasks** are what the reader does or sees in that phase, ending with its proof.
- **Score** is how much the reader can see working at that step: 5 means "I can see it working", 1 means "nothing to see yet". The scores climbing to 5 at the end of the MVP band are the light at the end of the tunnel.

```mermaid
journey
  title Server for the web app, from prompter's side
  section P1 Host
    Order the box: 2: prompter
    SSH in and check specs: 4: prompter
  section P2 Runtime + firewall
    Install runtime: 2: prompter, AI
    Curl hello from laptop: 4: prompter
  section P3 App deployed
    Open the public URL and use a feature: 5: prompter
  section P4 Backups
    Restore into scratch and re-run P3: 5: prompter
```

## Zoom

For any phase where something passes between two or more parties, add a `sequenceDiagram` under that phase's YAML, titled `Zoom: P<n>`. It shows where the thing crosses from one party to another, and that boundary is where plans fail.

- **The reader is always the first lane.** The first arrow leaves the reader and the last arrow returns to the reader, so every zoom reads as "what I do → what comes back to me". A service blueprint puts the person being served first for the same reason.
- **One lane per component or actor:** a service, a database, a supplier, a venue, a guest, an AI doing the phase. Keep to five lanes or fewer so it fits a phone; split the criterion if it needs more.
- **Arrows carry the thing that moves and its direction,** not a verb phrase. Correct: `OrderCreatedEvent -->`, `SignedContract -->`. Incorrect: "sends the order".
- **Every arrow traces back to a `requirements:` or `acceptance:` line.** An arrow with no matching line is an unspecified handover and must be resolved before the spec is issued.
- **Failure paths are in scope.** If `acceptance:` names a thing going wrong, show where it goes and how it gets back to the reader: the caterer who cancels, the request that 500s.

```mermaid
sequenceDiagram
  participant prompter
  participant Caterer
  participant Reserve as Reserve caterer

  Note over prompter,Caterer: Zoom: P3 catering
  prompter->>Caterer: CateringOrder(headcount, dietary needs)
  Caterer-->>prompter: OrderConfirmation
  Caterer--xWL: CancellationNotice
  prompter->>Reserve: FallbackOrder(headcount, dietary needs)
  Reserve-->>prompter: OrderConfirmation
```

The payoff is the trace test: pick any acceptance line and walk it lane to lane, from the reader and back to the reader. If it dead-ends, the spec is wrong now — not on the night, and not three weeks into the build.

## Diagrams that render

Lane ids are plain names that are not Mermaid keywords (`end`, `off`, `alt`, `opt`, `loop`, `par`, `note`, `box`). To show a long label, give the lane a short id and an alias: `participant Store as off-box store`. Where a renderer is available, render every diagram before issuing (`scripts/check_spec.py` does this).
