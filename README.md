 # YAQS Strong Simulation Benchmark Wrapper
 
 This script provides a minimal wrapper for running **strong simulation benchmarks** using the `mqt.yaqs` simulator on circuits defined in **OpenQASM 3** format. It measures **runtime** and **peak memory usage** during simulation.
 
 The script is designed for benchmarking **Matrix Product State (MPS)** simulations with configurable truncation parameters.
 
 # Requirements
 
 - Python 3.9+
 - mqt.yaqs
 - qiskit
 - psutil
 
 Example installation:
 
     pip install mqt.yaqs qiskit psutil
 
 # Usage
 
     python yaqs_bench.py [-i] circuit.qasm [max_bond_dim=4096] [threshold=1e-6]
 
 # Arguments
 
 | Argument | Description |
 |--------|-------------|
 | `circuit.qasm` | Path to an OpenQASM 3 circuit file |
 | `max_bond_dim` | Maximum MPS bond dimension (default: `4096`) |
 | `threshold` | Truncation threshold for discarded weight (default: `1e-6`) |
 
 # Flags
 
 | Flag | Description |
 |-----|-------------|
 | `-i` | Quiet benchmark mode. Prints only peak memory and runtime. |
 
 # Output
 
 Normal mode example:
 
     Loaded circuit.qasm: 20 qubits
     Simulation complete.
     Peak Memory: 542312 kB  Runtime: 12.381 s
 
 Quiet benchmark mode (-i):
 
     Peak Memory: 542312 (kB) Runtime: 12.381 (s)
 
 This format is intended for automated benchmarking pipelines.
 
 # Simulation Details
 
 The script performs **deterministic strong simulation** using an **MPS representation**.
 
 Simulation parameters:
 
 | Parameter | Value |
 |-----------|------|
 | num_traj | 1 |
 | max_bond_dim | User configurable |
 | min_bond_dim | 2 |
 | trunc_mode | discarded_weight |
 | threshold | User configurable |
 | get_state | True |
 | sample_layers | False |
 | num_mid_measurements | 0 |
 | num_threads | 1 |
 | parallel | False |
 
 The initial quantum state is the all-zero computational basis state.
 
 # Memory Measurement
 
 Peak memory usage is measured using:
 
     resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
 
 The value is reported in **kilobytes (kB)**.
 
 # Return Value
 
 The function `yaqs_strong_sim()` returns the final **MPS state**.
 
 Example:
 
     final_mps = yaqs_strong_sim("circuit.qasm")
 
 # Example Runs
 
 Basic run:
 
     python yaqs_bench.py ghz_30.qasm
 
 With custom parameters:
 
     python yaqs_bench.py ghz_30.qasm 8192 1e-8
 
 Quiet benchmark mode:
 
     python yaqs_bench.py -i ghz_30.qasm
 
 # File Structure
 
     yaqs_bench.py
     README.md
     circuits/
         example.qasm
 
 # Notes
 
 - The script assumes **OpenQASM 3** input circuits.
 - The simulation is **single-threaded** to ensure reproducible benchmarking.
 - Parallel simulation in YAQS is disabled (`parallel=False`).
