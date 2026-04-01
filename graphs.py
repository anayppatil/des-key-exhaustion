import matplotlib.pyplot as plt
import numpy as np

def success_rate_graph(des_rate, triple_des_rate, aes_rate):
    labels = ["DES (Vulnerable)", "3DES (Prevention)", "AES (Prevention)"]
    values = [des_rate, triple_des_rate, aes_rate]
    colors = ['red', 'orange', 'green']
    
    plt.figure(figsize=(8, 6))
    bars = plt.bar(labels, values, color=colors)
    plt.title("Attack Success Rate across Approaches")
    plt.ylabel("Success %")
    plt.ylim(0, 110)
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + 1, f'{yval}%', ha='center', va='bottom', fontsize=12)
    plt.show()

def time_vs_keysize(data_dict):
    keys = list(data_dict.keys())
    times = list(data_dict.values())
    
    plt.figure(figsize=(8, 6))
    plt.plot(keys, times, marker="o", linestyle='-', color='b')
    plt.fill_between(keys, times, color='b', alpha=0.1)
    
    # Adding theoretical extrapolation
    x_theoretical = np.linspace(min(keys), max(keys) + 4, 50)
    y_theoretical = times[0] * (2 ** (x_theoretical - keys[0]))
    plt.plot(x_theoretical, y_theoretical, 'r--', label='Theoretical Exponential Growth (O(2^n))')

    plt.title("Brute Force Time vs Key Bits (Search Space)")
    plt.xlabel("Key Subspace Entropy (Bits)")
    plt.ylabel("Execution Time (Seconds)")
    plt.yscale('log')
    plt.legend()
    plt.grid(True, which="both", ls="--")
    plt.show()

def confidentiality_graph():
    labels = ["DES", "3DES", "AES"]
    # Hypothetical scores out of 10 for Confidentiality, Integrity, Auth
    conf = [3, 7, 10]
    integ = [4, 6, 9]
    auth = [4, 6, 9]

    x = np.arange(len(labels))
    width = 0.25

    fig, ax = plt.subplots(figsize=(9, 6))
    ax.bar(x - width, conf, width, label='Confidentiality', color='purple')
    ax.bar(x, integ, width, label='Integrity', color='orange')
    ax.bar(x + width, auth, width, label='Authentication', color='teal')

    ax.set_ylabel('Security Score (out of 10)')
    ax.set_title('Comparison Across Different Solutions')
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylim(0, 12)
    ax.legend()
    
    plt.show()

def prevention_effectiveness():
    labels = ["Standard DES", "Rate Limiting", "Key Stretching", "AES / 3DES"]
    effectiveness = [0, 40, 85, 100] 
    
    plt.figure(figsize=(9, 6))
    plt.plot(labels, effectiveness, marker='o', linestyle='-', color='indigo', linewidth=3, markersize=10)
    plt.fill_between(labels, effectiveness, color='indigo', alpha=0.2)
    plt.title("Prevention Effectiveness Comparison")
    plt.ylabel("Mitigation Effectiveness (%)")
    plt.ylim(0, 110)
    plt.grid(True, linestyle='--')
    
    for i, v in enumerate(effectiveness):
        plt.text(i, v + 2, f"{v}%", ha='center', fontsize=11, fontweight='bold')
    
    plt.show()

def resource_usage(des_time, triple_des_time, aes_time):
    labels = ["DES", "3DES", "AES"]
    # Ensure times are valid even if not tested yet
    exec_time = [
        max(des_time, 0.001), 
        max(triple_des_time, 0.003), 
        max(aes_time, 0.001)
    ]
    # Memory footprints (theoretical relative metric for block ciphers):
    memory = [1.2, 3.6, 2.1] 

    x = np.arange(len(labels))
    width = 0.35

    fig, ax1 = plt.subplots(figsize=(9, 6))
    ax2 = ax1.twinx()

    bar1 = ax1.bar(x - width/2, exec_time, width, label='Execution Latency (Sec)', color='crimson')
    bar2 = ax2.bar(x + width/2, memory, width, label='Memory Footprint (MB)', color='navy')

    ax1.set_ylabel('Latency (Seconds, Log Scale)', color='crimson')
    ax2.set_ylabel('Memory (MB)', color='navy')
    ax1.set_yscale('log')
    
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels)
    plt.title("Resource Usage (Time / Memory)")
    
    # Combined legend
    lines_labels1 = [ax.get_legend_handles_labels() for ax in [ax1, ax2]]
    lines, labels_leg = [sum(lol, []) for lol in zip(*lines_labels1)]
    ax1.legend(lines, labels_leg, loc='upper right')
    
    plt.show()

def security_improvement():
    labels = ["DES baseline", "3DES (2-Key equivalent)", "AES-256"]
    improvement_factors = [1, 2**56, 2**200]
    
    plt.figure(figsize=(9, 6))
    # We use a horizontal bar chart
    y_pos = np.arange(len(labels))
    plt.barh(y_pos, improvement_factors, align='center', color=['gray', 'orange', 'green'])
    plt.yticks(y_pos, labels)
    plt.xscale('log')
    plt.xlabel('Search Space Multiplier (Log scale)')
    plt.title("Security Improvement Percentage (Search Space Expansion)")
    
    plt.show()