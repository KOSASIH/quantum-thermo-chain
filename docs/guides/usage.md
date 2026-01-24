# Quantum-Thermo-Chain Usage Guide

## Overview
This guide walks you through using **Quantum-Thermo-Chain** for tokenizing thermodynamics in a decentralized economy. Learn to run quantum simulations, deploy Joule-backed stablecoins, integrate energy grids, and monitor real-time throughput. Assumes basic knowledge of Python, Solidity, and blockchain.

## Prerequisites
- Python 3.9+, Node.js 16+, Rust 1.60+.
- IBM Quantum account (optional for real hardware).
- API keys for OpenEI/ENTSO-E.
- Ganache or testnet for contract testing.

## Quick Start
1. **Clone and Setup**:
   ```bash
   git clone https://github.com/KOSASIH/quantum-thermo-chain.git
   cd quantum-thermo-chain
   ./scripts/setup.sh  # Installs deps and configures quantum
   ```

2. **Run a Basic Simulation**:
   ```bash
   python src/grid_integration/simulators/fusion_simulator.py
   ```
   - Outputs plots and ledger data for fusion energy.

3. **Deploy Contracts**:
   ```bash
   python scripts/deploy_contracts.py
   ```
   - Deploys FusionJoule stablecoin to Sepolia.

4. **Start API**:
   ```bash
   python src/backend/api/energy_api.py
   ```
   - Access at `http://localhost:5000` for Web4 integration.

## Core Features

### Quantum Energy Optimization
Optimize thermodynamic entropy for energy grids.

```python
from src.quantum.algorithms.energy_optimizer import QuantumEnergyOptimizer

optimizer = QuantumEnergyOptimizer(num_qubits=4)
min_energy, grid_data, tokenized_joules = optimizer.optimize_energy()
print(f"Optimized Joules: {tokenized_joules}")
```

- **Tips**: Use real IBM backend for production. Monitor entropy reduction for efficiency gains.

### Smart Contract Deployment
Deploy Joule-backed stablecoins with quantum resistance.

```solidity
// Example: Mint tokens
contract.mintJoules(messageHash, quantumSignature);
```

- **Workflow**:
  1. Compile with `solc`.
  2. Deploy via `deploy_contracts.py`.
  3. Verify on Etherscan.

- **Security**: Use lattice-based signatures for PQ resistance. Audit for reentrancy.

### Grid Integration
Fetch real-time energy data.

```python
import asyncio
from src.grid_integration.apis.open_ei_client import OpenEIClient

async def fetch():
    async with OpenEIClient() as client:
        joules, carbon, efficiency = await client.get_energy_data()
        print(f"Data: {joules}, {carbon}, {efficiency}")

asyncio.run(fetch())
```

- **Advanced**: Cache data for high-frequency queries. Fallback to simulations if API fails.

### Simulation and Modeling
Run fusion reactor simulations.

```python
from src.grid_integration.simulators.fusion_simulator import FusionSimulator

sim = FusionSimulator()
df = sim.run_simulation(steps=100)
sim.plot_results(df)
```

- **Performance**: Use Monte Carlo for variability. Export to CSV for ledger debits.

### API and Web4 Integration
Build decentralized apps.

```javascript
// Frontend example (integrate with React/Web3)
const response = await fetch('/energy/data', {
  headers: { 'Authorization': `Bearer ${token}` }
});
const data = await response.json();
console.log(data);
```

- **Real-Time**: Use WebSockets for live updates.
  ```python
  sio.on('energy_update', (data) => console.log(data));
  ```

## Diagrams

### Architecture Flow
```mermaid
graph TD
    A[Quantum Optimizer] --> B[Energy API]
    B --> C[Smart Contracts]
    C --> D[Grid Integration]
    D --> E[Fusion Simulator]
    E --> F[Web4 Frontend]
```

### Thermodynamic Tokenization
```mermaid
sequenceDiagram
    participant User
    participant API
    participant Quantum
    participant Contract
    User->>API: Request energy data
    API->>Quantum: Optimize entropy
    Quantum->>Contract: Mint Joules
    Contract->>User: Tokenized energy
```

## Troubleshooting
- **Quantum Errors**: Check Qiskit Aer simulator. Ensure IBM token for hardware.
- **Contract Failures**: Verify gas limits. Use testnets for debugging.
- **API Timeouts**: Increase rate limits in `open_ei_client.py`.
- **Simulation Crashes**: Reduce `num_particles` in `FusionSimulator`.

## Best Practices
- **Security**: Store keys in `.env`. Use JWT for API auth.
- **Scalability**: Run simulations in parallel with asyncio.
- **Testing**: Execute `pytest tests/unit/` for coverage.
- **Contributing**: Follow `/docs/CONTRIBUTING.md` for PRs.

## Advanced Workflows
- **Closed-Loop Economy**: Combine optimizer + simulator for waste debiting.
- **Web4 Dashboard**: Integrate API with decentralized frontends for real-time viz.
- **AI Integration**: Add ML predictions to `energy_optimizer.py` for forecasting.

For more, see `/docs/architecture/` or open an issue.
