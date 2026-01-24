# Changelog

All notable changes to **Quantum-Thermo-Chain** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Quantum-resistant signatures in FusionJoule contracts using lattice-based crypto.
- Real-time WebSocket updates in API for live energy dashboards.
- Monte Carlo simulations in fusion simulator for variability modeling.
- CI/CD pipeline with quantum testing and multi-network deployments.

### Changed
- Optimized VQE circuits for faster entropy minimization (10x speedup on simulators).
- Updated energy APIs to include carbon debit calculations.

### Deprecated
- ECDSA fallback signatures (replaced by PQ crypto in v1.1.0).

### Removed
- Legacy simulation logs (now exported to JSON for ledger integration).

### Fixed
- Waste debiting edge cases in contracts (reentrancy protection added).
- API rate limiting for OpenEI fetches.

### Security
- Audited contracts with Mythril; no vulnerabilities found.

## [1.0.0] - 2023-10-01

### Added
- Initial release of Quantum-Thermo-Chain framework.
- Quantum energy optimizer with VQE for thermodynamic throughput.
- FusionJoule stablecoin contract with Joule pegging.
- OpenEI API client for real-time grid data.
- Flask API with JWT authentication.
- React Web4 dashboard with Chart.js visualizations.
- Comprehensive tests (unit, integration, quantum).
- Documentation suite including architecture and usage guides.
- MIT License and contributing guidelines.

### Changed
- N/A (initial release).

### Fixed
- N/A (initial release).

### Security
- Implemented .env for API keys; no hardcoded secrets.

## [0.1.0] - 2023-09-01 (Pre-Release)

### Added
- Prototype quantum circuits for energy optimization.
- Basic fusion simulator with entropy calculations.
- Sample data for testing thermodynamic models.

### Known Issues
- Quantum hardware access limited to IBM Aer simulator.
- Contracts not deployed to mainnet.

---

## Roadmap
- **v1.1.0**: AI-driven predictions for energy forecasting.
- **v2.0.0**: Full Web4 metaverse integration with VR fusion viz.
- **v3.0.0**: Global grid federation and decentralized AI.

For full commit history, see [GitHub](https://github.com/KOSASIH/quantum-thermo-chain/commits/main).
