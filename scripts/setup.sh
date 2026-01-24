#!/bin/bash

# Quantum-Thermo-Chain Setup Script
# Super-advanced setup for quantum-grid smart contracts environment.
# Handles quantum backends, blockchain tools, energy APIs, and thermodynamic simulations.
# Run with: chmod +x scripts/setup.sh && ./scripts/setup.sh

set -e  # Exit on any error
set -u  # Treat unset variables as errors

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'  # No Color

# Function to print colored messages
print_info() { echo -e "${GREEN}[INFO]${NC} $1"; }
print_warn() { echo -e "${YELLOW}[WARN]${NC} $1"; }
print_error() { echo -e "${RED}[ERROR]${NC} $1"; exit 1; }

# Detect OS
detect_os() {
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        OS="linux"
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        OS="macos"
    elif [[ "$OSTYPE" == "msys" ]] || [[ "$OSTYPE" == "win32" ]]; then
        OS="windows"
    else
        print_error "Unsupported OS: $OSTYPE"
    fi
    print_info "Detected OS: $OS"
}

# Check prerequisites
check_prereqs() {
    print_info "Checking prerequisites..."
    command -v python3 >/dev/null 2>&1 || print_error "Python 3.9+ required. Install from https://python.org"
    python3 -c "import sys; sys.version_info >= (3,9) or sys.exit(1)" || print_error "Python 3.9+ required"
    command -v pip3 >/dev/null 2>&1 || print_error "pip3 required"
    command -v node >/dev/null 2>&1 || print_error "Node.js 16+ required. Install from https://nodejs.org"
    node -v | grep -q "v16\|v17\|v18\|v19\|v20" || print_error "Node.js 16+ required"
    command -v cargo >/dev/null 2>&1 || print_error "Rust 1.60+ required. Install from https://rustup.rs"
    cargo --version | grep -q "1.60\|1.61\|1.62\|1.63\|1.64\|1.65\|1.66\|1.67\|1.68\|1.69\|1.70" || print_error "Rust 1.60+ required"
    command -v solc >/dev/null 2>&1 || print_warn "Solidity compiler not found. Installing via solc-select..."
    print_info "Prerequisites OK"
}

# Setup quantum environment
setup_quantum() {
    print_info "Setting up quantum environment..."
    pip3 install qiskit qiskit-aer qiskit-ibmq-provider --quiet
    print_info "IBM Quantum account setup (optional for real hardware):"
    read -p "Do you have an IBM Quantum token? (y/n): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        read -p "Enter your IBM Quantum token: " IBM_TOKEN
        python3 -c "from qiskit import IBMQ; IBMQ.save_account('$IBM_TOKEN', overwrite=True)"
        print_info "IBM Quantum configured for fusion simulations"
    else
        print_warn "Using Aer simulator only. Get a token at https://quantum-computing.ibm.com/"
    fi
    # Test quantum circuit
    python3 -c "from qiskit import QuantumCircuit; qc = QuantumCircuit(2); qc.h(0); qc.cx(0,1); print('Quantum circuit test: OK')" || print_error "Quantum setup failed"
}

# Install dependencies
install_deps() {
    print_info "Installing Python dependencies..."
    pip3 install -r requirements.txt --quiet
    print_info "Installing Node.js dependencies..."
    npm install --silent
    print_info "Building Rust simulations..."
    cargo build --release --quiet
    print_info "Installing Solidity tools..."
    pip3 install solc-select py-solc-x --quiet
    solc-select install 0.8.19
    solc-select use 0.8.19
    print_info "Dependencies installed"
}

# Configure energy grid APIs
configure_apis() {
    print_info "Configuring energy grid APIs..."
    if [ ! -f .env ]; then
        touch .env
        print_warn ".env file created. Add your API keys below."
    fi
    echo "# Energy Grid APIs" >> .env
    read -p "Enter OpenEI API key (or press Enter to skip): " OPENEI_KEY
    [ -n "$OPENEI_KEY" ] && echo "OPENEI_API_KEY=$OPENEI_KEY" >> .env
    read -p "Enter ENTSO-E API key (or press Enter to skip): " ENTSOE_KEY
    [ -n "$ENTSOE_KEY" ] && echo "ENTSOE_API_KEY=$ENTSOE_KEY" >> .env
    print_info "API configuration complete. Edit .env for more keys."
}

# Setup quantum-resistant crypto
setup_crypto() {
    print_info "Setting up post-quantum cryptography..."
    pip3 install pqcrypto --quiet
    python3 -c "import pqcrypto; print('PQ Crypto test: OK')" || print_error "PQ Crypto setup failed"
    print_info "Quantum-resistant signatures ready for contracts"
}

# Final checks
final_checks() {
    print_info "Running final checks..."
    python3 -c "import qiskit, web3, numpy, sympy; print('Core imports: OK')" || print_error "Import check failed"
    print_info "Setup complete! Run 'python src/quantum/algorithms/energy_optimizer.py' to test."
}

# Main execution
main() {
    print_info "Starting Quantum-Thermo-Chain setup..."
    detect_os
    check_prereqs
    setup_quantum
    install_deps
    configure_apis
    setup_crypto
    final_checks
    print_info "🎉 Setup successful! Quantum-grid smart contracts ready."
}

main "$@"
