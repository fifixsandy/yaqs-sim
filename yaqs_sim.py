"""
YAQS Strong Simulation Benchmark Wrapper
Usage: python yaqs_bench.py [-i] circuit.qasm [max_bond_dim=4096] [threshold=1e-6]
-i: "Peak Memory: xxx (kB) Runtime: xxx (s)"
"""

import sys
import time
import resource
import psutil
from pathlib import Path
from mqt.yaqs.simulator import run
from mqt.yaqs.core.data_structures.networks import MPS
from qiskit.qasm3 import load
from mqt.yaqs.core.data_structures.simulation_parameters import StrongSimParams

def get_peak_memory_kb() -> float:
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss

def yaqs_strong_sim(qasm_path: Path, max_bond_dim: int = 4096, threshold: float = 1e-6, quiet: bool = False):
    """Run YAQS strong simulation on OpenQASM file."""
    # Load circuit
    qc = load(qasm_path)
    n_qubits = qc.num_qubits
    
    if not quiet:
        print(f"Loaded {qasm_path}: {n_qubits} qubits")
    
    # Initial state
    state = MPS(n_qubits, state="zeros")
    
    sim_params = StrongSimParams(
        observables=None,
        num_traj=1,                          # deterministic
        max_bond_dim=max_bond_dim,
        min_bond_dim=2,
        trunc_mode="discarded_weight",
        threshold=threshold,
        get_state=True,                      # we want state in the end after simulation
        sample_layers=False,
        num_mid_measurements=0,
        show_progress=False,
        num_threads=1
    )
    
    # Measure memory before
    mem_before = get_peak_memory_kb()
    
    # Time simulation
    start_time = time.perf_counter()
    run(state, qc, sim_params, parallel=False)
    runtime = time.perf_counter() - start_time
    
    # Peak memory during run
    peak_mem = get_peak_memory_kb()
    
    if quiet:
        print(f"Peak Memory: {peak_mem:.0f} (kB) Runtime: {runtime:.3f} (s)")
    else:
        print("Simulation complete.")
        print(f"Peak Memory: {peak_mem:.0f} kB  Runtime: {runtime:.3f} s")
    
    return sim_params.output_state

if __name__ == "__main__":
    quiet = "-i" in sys.argv
    args = [a for a in sys.argv[1:] if a != "-i"]
    
    if len(args) < 1:
        print("Usage: python yaqs_bench.py [-i] circuit.qasm [max_bond_dim=4096] [threshold=1e-6]")
        sys.exit(1)
    
    qasm_file = Path(args[0])
    max_bond = int(args[1]) if len(args) > 1 else 4096
    thresh = float(args[2]) if len(args) > 2 else 1e-6
    
    final_mps = yaqs_strong_sim(qasm_file, max_bond, thresh, quiet=quiet)

