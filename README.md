# des-key-exhaustion

A Python-based GUI dashboard to simulate brute-force attacks on DES encryption and benchmark modern alternatives (3DES, AES) alongside operational defenses (rate limiting, artificial delay).

The goal of this project is to provide a straightforward way to visualize why 56-bit DES is vulnerable to exhaustion attacks, and how moving to larger keys or implementing friction stops brute-force attempts entirely.

## Setup

You'll need Python 3 installed. The GUI uses `tkinter`, which comes pre-installed with most Python distributions. 

To view the analytical graphs, you need `matplotlib` and `numpy`:

```bash
pip install matplotlib numpy
```

*(If you're on Linux and get a tkinter import error, you might need to grab it from your package manager, e.g., `sudo apt install python3-tk`)*

## Project Structure

- `gui.py` - The main dashboard application. Run this to start the tool.
- `des.py` - Custom implementation of the basic DES algorithm.
- `triple_des.py` & `aes.py` - 3DES and AES-256 implementations used to demonstrate secure alternatives.
- `attack.py` - The brute-force engine that runs the key exhaustion sweep.
- `defences.py` - Contains the logic for rate limiting, iteration delays, and key rotation.
- `testcases.py` - Script to run batch tests against the active configuration.
- `graphs.py` - Generates the matplotlib performance and comparison graphs.
- `partial_attack.py` - A lightweight, terminal-only version of the exhaustion test.

## How to Use

1. Open a terminal and run `python gui.py` (or `python3 gui.py`).
2. **Set the key size:** In the UI, you can lower the DES key bit-size (default is 16 bits). This reduces the search space so the brute-force attack finishes in seconds rather than years so you can actually watch it happen.
3. **Generate & Attack:** Click "Generate Vulnerable Keys" to encrypt a payload, then click "Run Attack" to watch the brute-force engine crack it.
4. **Test Defenses:** 
   - Check boxes like "Iteration Delay" or "Active Rate Limiting" before attacking to see how injecting operational friction kills the attack speed.
   - Click "Apply Triple DES" or "Apply AES" to swap the active encryption protocol. If you run brute-force tests after this, it will fail and return a 0% crack rate.
5. **Run Batch Tests:** Click "Run 25 Automated Tests" to quickly simulate success rates across the exact configuration you currently have active.
6. **Graphs:** Click "Show Evaluation Graphs" to pop open windows plotting execution times, memory usage, and attack success rates.