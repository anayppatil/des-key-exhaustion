# des-key-exhaustion

This project is a simple Python GUI tool that demonstrates how **DES encryption can be broken using a brute-force attack**. It also compares DES with stronger encryption methods like **Triple DES and AES** to show why modern encryption algorithms are more secure.

The dashboard allows you to simulate a key exhaustion attack and observe how long it takes to crack the key. You can also enable simple defenses like **rate limiting and delays** to see how they slow down brute-force attacks.

The goal of this project is to **show why DES is considered insecure today** and why stronger encryption methods are needed.

---

## Setup

Make sure **Python 3** is installed on your system.

The GUI uses **tkinter**, which usually comes pre-installed with Python.

To generate graphs, install the following packages:

```bash
pip install matplotlib numpy
```

If you get a tkinter import error, install it using:

```bash
sudo apt install python3-tk
```

## Project Files

- `gui.py` – Main dashboard application  
- `des.py` – Basic DES implementation  
- `triple_des.py` – Triple DES implementation  
- `aes.py` – AES-256 implementation  
- `attack.py` – Brute-force attack logic  
- `defences.py` – Rate limiting and delay features  
- `testcases.py` – Script to run automated tests  
- `graphs.py` – Generates performance graphs  
- `partial_attack.py` – A smaller brute-force attack simulation

---

## How to Use

1. Run the application:

```bash
python gui.py
```

2. Set the **key size**.  
   For demonstration purposes, the default is **16 bits** so the brute-force attack finishes quickly.

3. Click **Generate Vulnerable Keys** to encrypt a message.

4. Click **Run Attack** to start the brute-force simulation.

5. Enable **defense options** like iteration delay or rate limiting to see how they slow down the attack.

6. Switch the encryption algorithm to **Triple DES or AES** to see how stronger algorithms resist brute-force attacks.

7. Click **Run 25 Automated Tests** to perform multiple simulations.

8. Click **Show Evaluation Graphs** to view charts showing execution time, memory usage, and attack success rate.