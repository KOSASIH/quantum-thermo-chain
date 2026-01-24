# Contributing to Quantum-Thermo-Chain

Thank you for your interest in **Quantum-Thermo-Chain**! This guide helps you contribute effectively to our decentralized framework for tokenizing thermodynamics. We welcome contributions in quantum algorithms, smart contracts, energy simulations, and Web4 frontends.

## Code of Conduct
- Be respectful and inclusive.
- Follow the MIT License.
- Report security issues privately to maintainers.

## Getting Started
1. **Fork and Clone**: Fork the repo, then `git clone https://github.com/KOSASIH/quantum-thermo-chain.git`.
2. **Setup Environment**: Run `./scripts/setup.sh` for dependencies.
3. **Create a Branch**: `git checkout -b feature/your-feature`.
4. **Make Changes**: Follow the guidelines below.
5. **Test**: Run `pytest` and `npm test`.
6. **Submit PR**: Push and open a pull request with a clear description.

## Contribution Guidelines

### Coding Standards
- **Python**: Follow PEP 8. Use Black for formatting (`black src/`).
- **Solidity**: Use OpenZeppelin standards. Run Slither for security audits.
- **JavaScript/React**: Use ESLint (`npm run lint`). Follow React best practices.
- **Rust**: Use `cargo fmt` and `cargo clippy`.
- **Commits**: Use conventional commits (e.g., `feat: add quantum optimizer`).

### Quantum-Specific Contributions
- **Algorithms**: Ensure VQE circuits are optimized for entropy minimization. Test on Aer simulator first.
- **Simulations**: Validate physics (e.g., Boltzmann constants) in fusion models.
- **Signatures**: Use PQ crypto for production; document fallback to ECDSA.

### Smart Contract Contributions
- **Testing**: Use Hardhat for unit tests. Cover edge cases like reentrancy.
- **Audits**: Run Mythril or Certik scans before PR.
- **Gas Optimization**: Minimize costs for thermodynamic throughput queries.

### Testing Protocols
- **Unit Tests**: Cover all functions in `tests/unit/`.
- **Integration Tests**: Run `tests/integration/test_full_workflow.py` for end-to-end.
- **Quantum Tests**: Validate circuits with Qiskit Aer.
- **Coverage**: Aim for >90% with pytest-cov.

### Documentation
- Update `/docs/` for new features.
- Use Mermaid for diagrams.
- Include code examples in `/docs/guides/`.

### Security Reviews
- Never commit keys or tokens (use `.env`).
- Audit for vulnerabilities in quantum oracles.
- Report issues via GitHub Security tab.

### CI/CD Integration
- PRs trigger `.github/workflows/ci.yml`.
- Ensure builds pass before merging.
- Update `config/contract_addresses.json` for new deployments.

### Issue Reporting
- Use templates in `/.github/ISSUE_TEMPLATE/`.
- Label: `bug`, `feature`, `quantum`, `blockchain`.

### Review Process
- Maintainers review PRs within 7 days.
- Require at least 2 approvals.
- Squash merges for clean history.

## Advanced Workflows
- **Quantum Hardware**: Contribute IBM Q access optimizations.
- **Energy APIs**: Add new grid integrations (e.g., EIA).
- **Web4 Enhancements**: Improve dashboard with VR for fusion viz.

For questions, open a discussion or email maintainers. Happy contributing to the future of energy economies!
