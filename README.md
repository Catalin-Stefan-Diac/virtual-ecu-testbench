# virtual-ecu-testbench

A virtual ECU test bench for automotive diagnostics. Simulated ECUs answer
UDS requests over a virtual CAN bus, and an automated pytest suite checks
them, with no hardware needed. It runs on any laptop and in CI.

> Status: week 1 of 12. The virtual CAN bus and its smoke tests are done.
> See the roadmap below.

## Quick start

```bash
git clone https://github.com/Catalin-Stefan-Diac/virtual-ecu-testbench.git
cd virtual-ecu-testbench
python -m venv .venv
# Windows: .venv\Scripts\activate    Linux/macOS: source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

## Roadmap

- [x] Virtual CAN bus and smoke tests
- [ ] UDS server: sessions (0x10), TesterPresent (0x3E), ECUReset (0x11), negative responses
- [ ] Data identifiers (0x22, 0x2E) and SecurityAccess (0x27)
- [ ] DTCs (0x19, 0x14) and periodic signals from a DBC file
- [ ] Requirements traceability (requirement IDs on tests, generated matrix)
- [ ] Robot Framework keyword library
- [ ] CI: GitHub Actions, Jenkinsfile, Docker image
- [ ] Fault injection and timing tests (P2, P2*)
- [ ] UDS over DoIP (Ethernet)
- [ ] Multi-ECU setup with a gateway
- [ ] MCP server so an AI agent can run diagnostics

## License

Apache-2.0
