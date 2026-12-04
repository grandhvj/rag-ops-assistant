# Fiber Optic and OTDR Troubleshooting

## When to Use OTDR Testing
Use an OTDR (Optical Time Domain Reflectometer) when a fiber link shows loss, intermittent connectivity, or a complete outage. OTDR testing sends light pulses down the fiber and measures reflections to locate breaks, bends, bad splices, and dirty connectors, and to measure loss over distance.

## OTDR Troubleshooting Steps
1. Clean and inspect both connectors before testing — most fiber issues are contamination, not cable damage.
2. Connect the OTDR with a launch fiber so the first connector can be measured accurately.
3. Run the trace and compare it against the baseline trace for that link.
4. Identify events on the trace: a sharp spike with high loss usually means a bad splice or connector; a gradual slope change can mean a macrobend; a large reflective event at an unexpected distance usually means a break.
5. Record the distance to the fault, inspect that physical location, and repair or re-splice as needed.
6. Re-test after the repair and save the new trace as the updated baseline.

## Fiber Splicing Best Practice
Strip and cleave the fiber cleanly, align the cores in the fusion splicer, protect the splice with a heat-shrink sleeve, and route the splice in the tray without tight bends. Always test the splice with the OTDR after completion and document the loss value.

## MPO Cabling Checks
For MPO fiber cabling, verify polarity (Type A/B/C) matches the design, confirm all fibers in the array are seated, clean the MPO end faces with an MPO-specific cleaner, and check that no pin/guide misalignment is present before blaming the cable itself.

> Note: This is a generic, publicly-known best-practice guide written for a personal portfolio project. It is not any employer's procedure or SOP.
