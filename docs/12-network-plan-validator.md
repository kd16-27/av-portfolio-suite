# Offline AV Network Inventory Validator

Validates a **fictional planning spreadsheet** against a declared VLAN/subnet policy using only Python's standard library. Nothing is pinged, scanned, or contacted.

```bash
cd ~/Projects/av-portfolio-suite
python3 -m network.validator \
  --csv configs/network-plan.csv \
  --policy configs/network-policy.example.json \
  --out reports/network-plan-validation.json
python3 -m unittest discover -s tests -v
```

Checks for duplicate devices/IPs, unknown VLANs, mismatched VLAN names, addresses outside their specified IPv4 subnet, network/broadcast addresses, invalid PoE and criticality fields, and invalid address-assignment methods.

Exit codes: 0 design validation passed; 1 design issues found; 2 missing/invalid input. **Passing means the planned CSV is internally consistent, not that the actual network has been commissioned or audited.**

Only use original synthetic/demo input for the public repository. Actual government or customer IP schedules, architecture diagrams, and access details belong only in their approved environments.
