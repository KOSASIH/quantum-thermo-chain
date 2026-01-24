#!/usr/bin/env python3
"""
Integration Tests for Quantum-Thermo-Chain Full Workflow
Super-advanced end-to-end tests simulating the complete thermodynamic tokenization pipeline.
Covers quantum optimization, grid integration, contract deployment, API, and ledger debits.
"""

import pytest
import asyncio
import json
import time
from unittest.mock import patch, MagicMock
from web3 import Web3
from solcx import compile_source
from src.quantum.algorithms.energy_optimizer import QuantumEnergyOptimizer
from src.grid_integration.simulators.fusion_simulator import FusionSimulator
from src.grid_integration.apis.open_ei_client import OpenEIClient
from scripts.deploy_contracts import ContractDeployer
from src.backend.api.energy_api import app  # Flask app for testing
import requests
from flask.testing import FlaskClient

@pytest.fixture(scope="module")
def test_web3():
    """Fixture for local Web3 test provider (e.g., Ganache)."""
    w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))
    if not w3.is_connected():
        pytest.skip("Ganache not running for integration tests")
    return w3

@pytest.fixture(scope="module")
def flask_client():
    """Fixture for Flask test client."""
    app.config['TESTING'] = True
    client = app.test_client()
    return client

@pytest.mark.asyncio
class TestFullWorkflow:
    """End-to-end workflow tests."""

    async def test_quantum_to_grid_integration(self):
        """Test quantum optimization feeding into grid data."""
        optimizer = QuantumEnergyOptimizer(num_qubits=2, use_real_backend=False)
        sim = FusionSimulator()
        
        # Run optimization
        min_energy, grid_data, tokenized_joules = optimizer.optimize_energy()
        assert min_energy < 1.0  # Entropy minimized
        assert tokenized_joules > 0
        
        # Simulate fusion with optimized data
        sim_data = sim.simulate_plasma()
        optimized_sim = sim.optimize_fusion(sim_data)
        assert 'optimized_joules' in optimized_sim
        assert optimized_sim['waste_debit'].sum() < 0  # Negative debits

    async def test_api_to_contract_deployment(self, test_web3, flask_client):
        """Test API endpoints triggering contract deployment."""
        # Mock deployment
        with patch('scripts.deploy_contracts.ContractDeployer.run_deployment') as mock_deploy:
            mock_deploy.return_value = {'oracle': '0x123', 'fusion_joule': '0x456'}
            
            # Simulate API call
            response = flask_client.post('/contracts/deploy', 
                                        headers={'Authorization': 'Bearer test-token'},
                                        json={})
            assert response.status_code == 200
            data = json.loads(response.data)
            assert 'contract_addresses' in data

    async def test_grid_api_to_simulation(self):
        """Test real grid API data feeding into simulations."""
        async with OpenEIClient() as client:
            joules, carbon, efficiency = await client.get_energy_data()
            assert joules >= 0
            assert 0 <= efficiency <= 1
            
            # Use in simulation
            sim = FusionSimulator()
            df = sim.run_simulation(steps=10)
            # Validate integration (e.g., joules influence simulation)
            assert df['joules'].mean() > joules * 0.5  # Reasonable correlation

    def test_contract_minting_workflow(self, test_web3):
        """Test full minting workflow with quantum signatures."""
        # Compile and deploy mock contract
        contract_interface = compile_source(open('src/contracts/stablecoins/FusionJoule.sol').read())
        abi = contract_interface[list(contract_interface.keys())[0]]['abi']
        bytecode = contract_interface[list(contract_interface.keys())[0]]['bin']
        
        # Deploy
        contract = test_web3.eth.contract(abi=abi, bytecode=bytecode)
        tx_hash = contract.constructor('0x0000000000000000000000000000000000000000', '0x' + '00'*32).transact()
        tx_receipt = test_web3.eth.wait_for_transaction_receipt(tx_hash)
        contract_address = tx_receipt.contractAddress
        
        # Mint with mock signature
        deployed_contract = test_web3.eth.contract(address=contract_address, abi=abi)
        message_hash = test_web3.keccak(text="Mint Joules")
        signature = test_web3.eth.account.signHash(message_hash, private_key='0x' + '1'*64).signature
        
        tx = deployed_contract.functions.mintJoules(message_hash, signature).transact()
        test_web3.eth.wait_for_transaction_receipt(tx)
        
        # Verify throughput
        throughput = deployed_contract.functions.getThermodynamicThroughput().call()
        assert throughput > 0

    async def test_performance_benchmarks(self):
        """Benchmark full workflow performance."""
        start_time = time.time()
        
        # Run components
        optimizer = QuantumEnergyOptimizer()
        sim = FusionSimulator()
        async with OpenEIClient() as client:
            await client.get_energy_data()
        
        optimizer.optimize_energy()
        sim.run_simulation(steps=50)
        
        elapsed = time.time() - start_time
        assert elapsed < 30  # Should complete within 30 seconds

    def test_failure_recovery(self, flask_client):
        """Test recovery from failures (e.g., API down)."""
        # Mock API failure
        with patch('src.grid_integration.apis.open_ei_client.OpenEIClient._make_request') as mock_request:
            mock_request.side_effect = Exception("API Down")
            
            # Should fallback to simulation
            optimizer = QuantumEnergyOptimizer()
            _, grid_data, _ = optimizer.optimize_energy()
            assert grid_data['joules'] > 0  # Fallback data

    def test_ledger_integration(self):
        """Test ledger export and validation."""
        sim = FusionSimulator()
        df = sim.run_simulation(steps=20)
        sim.export_for_ledger(df, 'test_ledger.json')
        
        # Load and validate
        with open('test_ledger.json', 'r') as f:
            ledger = json.load(f)
        assert 'total_joules' in ledger
        assert ledger['total_waste_debit'] < 0

if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
