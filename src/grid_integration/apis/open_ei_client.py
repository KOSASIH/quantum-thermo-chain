#!/usr/bin/env python3
"""
OpenEI API Client for Quantum-Thermo-Chain
Super-advanced client for fetching real-time energy grid data from OpenEI.
Integrates with quantum optimizers for thermodynamic tokenization and waste debiting.
Supports caching, async queries, and fallback simulations for fusion reactors.
"""

import os
import json
import asyncio
import logging
from typing import Dict, List, Optional, Tuple
import aiohttp  # For async HTTP requests
import pandas as pd
from cachetools import TTLCache  # TTL caching for API responses
from dotenv import load_dotenv
from src.quantum.algorithms.energy_optimizer import QuantumEnergyOptimizer  # For integration

# Load environment variables
load_dotenv()

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class OpenEIClient:
    """
    Advanced client for OpenEI API with quantum-thermodynamic integration.
    """
    
    BASE_URL = "https://api.openei.org"
    CACHE_TTL = 300  # 5 minutes cache
    RATE_LIMIT_DELAY = 1.0  # Seconds between requests
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('OPENEI_API_KEY')
        if not self.api_key:
            logger.warning("No OpenEI API key; using simulated data")
        self.cache = TTLCache(maxsize=100, ttl=self.CACHE_TTL)
        self.session: Optional[aiohttp.ClientSession] = None
        self.optimizer = QuantumEnergyOptimizer(num_qubits=4, use_real_backend=False)
    
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    async def _make_request(self, endpoint: str, params: Dict[str, str]) -> Dict:
        """Makes async API request with caching and error handling."""
        cache_key = f"{endpoint}_{json.dumps(params, sort_keys=True)}"
        if cache_key in self.cache:
            logger.info("Using cached data")
            return self.cache[cache_key]
        
        if not self.session:
            raise RuntimeError("Client not initialized with async context")
        
        url = f"{self.BASE_URL}{endpoint}"
        params['api_key'] = self.api_key
        params['format'] = 'json'
        
        await asyncio.sleep(self.RATE_LIMIT_DELAY)  # Rate limiting
        try:
            async with self.session.get(url, params=params) as response:
                response.raise_for_status()
                data = await response.json()
                self.cache[cache_key] = data
                logger.info(f"Fetched data from {endpoint}")
                return data
        except aiohttp.ClientError as e:
            logger.error(f"API request failed: {e}")
            return self._simulate_data(params)
    
    def _simulate_data(self, params: Dict[str, str]) -> Dict:
        """Fallback simulation for fusion reactor data."""
        logger.info("Simulating energy data")
        _, grid_data, _ = self.optimizer.optimize_energy()
        return {
            'results': [{
                'joules': grid_data['joules'],
                'carbon_emissions': grid_data['carbon'],
                'efficiency': grid_data['efficiency'],
                'timestamp': pd.Timestamp.now().isoformat()
            }]
        }
    
    async def get_utility_rates(self, limit: int = 10) -> List[Dict]:
        """Fetches utility rates data."""
        params = {'limit': str(limit)}
        data = await self._make_request('/utility_rates', params)
        return data.get('results', [])
    
    async def get_energy_data(self, region: str = 'US') -> Tuple[float, float, float]:
        """
        Fetches aggregated energy data: joules, carbon, efficiency.
        Optimized for thermodynamic tokenization.
        """
        rates = await self.get_utility_rates(limit=1)
        if not rates:
            joules, carbon, efficiency = 1000.0, 50.0, 0.85  # Defaults
        else:
            rate = rates[0]
            joules = rate.get('joules', 1000.0)
            carbon = rate.get('carbon_emissions', 50.0)
            efficiency = rate.get('efficiency', 0.85) / 100  # Normalize to 0-1
        
        # Integrate quantum optimization
        optimized_data = self.optimizer.fetch_grid_data()
        joules = (joules + optimized_data['joules']) / 2  # Average for stability
        carbon = (carbon + optimized_data['carbon']) / 2
        efficiency = (efficiency + optimized_data['efficiency']) / 2
        
        logger.info(f"Aggregated data: Joules={joules:.2f}, Carbon={carbon:.2f}, Efficiency={efficiency:.2f}")
        return joules, carbon, efficiency
    
    async def get_historical_data(self, start_date: str, end_date: str) -> pd.DataFrame:
        """Fetches historical energy data for analysis."""
        params = {'start': start_date, 'end': end_date, 'limit': '100'}
        data = await self._make_request('/energy_data/historical', params)
        df = pd.DataFrame(data.get('results', []))
        if df.empty:
            # Simulate historical data
            dates = pd.date_range(start=start_date, end=end_date, freq='D')
            df = pd.DataFrame({
                'date': dates,
                'joules': [self.optimizer.fetch_grid_data()['joules'] + i*10 for i in range(len(dates))],
                'carbon': [self.optimizer.fetch_grid_data()['carbon'] + i for i in range(len(dates))],
                'efficiency': [0.8 + 0.01*i for i in range(len(dates))]
            })
        return df
    
    def export_data(self, data: Dict, filename: str, format: str = 'json'):
        """Exports data for ledger or dashboard integration."""
        if format == 'json':
            with open(filename, 'w') as f:
                json.dump(data, f, indent=4)
        elif format == 'csv':
            df = pd.DataFrame(data.get('results', []))
            df.to_csv(filename, index=False)
        logger.info(f"Data exported to {filename}")
    
    async def monitor_realtime(self, interval: int = 60) -> None:
        """Monitors real-time data at intervals for Web4 dashboards."""
        while True:
            joules, carbon, efficiency = await self.get_energy_data()
            # Simulate sending to dashboard (integrate with Web3/Web4)
            logger.info(f"Real-time: J={joules}, C={carbon}, E={efficiency}")
            await asyncio.sleep(interval)

async def main():
    """Example usage."""
    async with OpenEIClient() as client:
        # Fetch current data
        joules, carbon, efficiency = await client.get_energy_data()
        print(f"Current Energy Data: Joules={joules}, Carbon={carbon}, Efficiency={efficiency}")
        
        # Fetch historical
        df = await client.get_historical_data('2023-01-01', '2023-01-05')
        print(df.head())
        
        # Export
        client.export_data({'results': df.to_dict('records')}, 'energy_data.json')
        
        # Monitor (run in background)
        # asyncio.create_task(client.monitor_realtime())

if __name__ == "__main__":
    asyncio.run(main())
