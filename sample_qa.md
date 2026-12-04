# Sample Q&A

Real runs of the CLI, captured verbatim (December 2026, v1.0.0):

```bash
python -m rag_ops.cli "<question>"
```

---

### Q: How do I troubleshoot a fiber optic connectivity issue with OTDR?

```
Question: How do I troubleshoot a fiber optic connectivity issue with OTDR?

Answer (grounded in the generic best-practice knowledge base):
- Use an OTDR (Optical Time Domain Reflectometer) when a fiber link shows loss, intermittent connectivity, or a complete outage. OTDR testing sends light pulses down the fiber and measures reflections to locate breaks, bends, bad splices, and dirty connectors, and to measure loss over distance.
  [Source: fiber-otdr-troubleshooting.md — When to Use OTDR Testing | relevance 0.248]
- If the issue is not resolved at the physical and link layers, open or update a ticket with the symptoms, the checks already performed, OTDR or test results if fiber is involved, and the affected rack and port. Manage the ticket through resolution and record the root cause.
  [Source: connectivity-troubleshooting.md — Escalation and Tickets | relevance 0.195]
- Strip and cleave the fiber cleanly, align the cores in the fusion splicer, protect the splice with a heat-shrink sleeve, and route the splice in the tray without tight bends. Always test the splice with the OTDR after completion and document the loss value.
  [Source: fiber-otdr-troubleshooting.md — Fiber Splicing Best Practice | relevance 0.123]
```

### Q: What are the steps to bring up a new AI server rack?

```
Question: What are the steps to bring up a new AI server rack?

Answer (grounded in the generic best-practice knowledge base):
- After installation, validate hardware before handing the rack over: confirm every server powers on cleanly, check front-panel and BMC status for faults, verify all network links come up at the expected speed, and run the standard hardware validation checks to ensure every server operates accurately and reliably.
  [Source: gb300-rack-bringup.md — Hardware Validation Checks | relevance 0.148]
- GB300 racks are high-density AI compute systems with very high power and cooling demands. Confirm power capacity per rack before energising, verify airflow direction matches the aisle containment design, and never block intake or exhaust paths with cable bundles.
  [Source: gb300-rack-bringup.md — High-Density AI Compute Considerations | relevance 0.137]
- Position the rack on its marked floor tile, level and anchor it, connect power whips to the correct PDUs, install rack equipment from the bottom up for stability, and manage network cabling with proper bend radius and labeling on every run.
  [Source: gb300-rack-bringup.md — Rack Installation Sequence | relevance 0.127]
```

### Q: How do I diagnose a network connectivity problem in a data center?

```
Question: How do I diagnose a network connectivity problem in a data center?

Answer (grounded in the generic best-practice knowledge base):
- Start with the physical layer: confirm the cable is seated at both ends, check link lights, swap in a known-good cable, and verify the correct port on the switch and the server. Most connectivity issues in a data center are physical, not logical.
  [Source: connectivity-troubleshooting.md — First Checks | relevance 0.256]
- Follow site safety procedures at all times: correct PPE, no work on energised equipment outside approved procedures, keep work areas organised, and maintain compliance with data center standards during every troubleshooting task. > Note: This is a generic, publicly-known best-practice guide written for a personal portfolio project. It is not any employer's procedure or SOP.
  [Source: connectivity-troubleshooting.md — Safety and Compliance | relevance 0.122]
- Work layer by layer — physical, link, network, then application. Test one change at a time, document what changed, and re-test after each step so the actual fix is known and repeatable.
  [Source: connectivity-troubleshooting.md — Systematic Isolation | relevance 0.065]
```
