import time
import random
from des import des_encrypt_block, des_decrypt_block

def create_des_key(effective_val, n_bits):
    key = 0
    bit_pos_in_key = 1
    for i in range(n_bits):
        bit = (effective_val >> i) & 1
        key |= (bit << bit_pos_in_key)
        bit_pos_in_key += 1
        if bit_pos_in_key % 8 == 0:
            bit_pos_in_key += 1
    return key

def brute_force_attack(pt, ct, n_bits, rounds=16):
    start_time = time.time()
    max_val = 1 << n_bits
    for guess in range(max_val):
        guess_key = create_des_key(guess, n_bits)
        decrypted = des_decrypt_block(ct, guess_key, rounds)
        if decrypted == pt:
            end_time = time.time()
            return guess_key, end_time - start_time
            
    return None, time.time() - start_time

def run_simulation():
    pt = 0x5345435552494E47  # 'SECURING'
    
    print("--- DES Brute-Force Partial Attack Results ---")
    
    test_bit_sizes = [8, 10, 12, 14, 16, 18, 20]
    rounds = 4
    
    for bits in test_bit_sizes:
        print(f"\n[+] Testing Subspace: {bits} bits (Search Space: 2^{bits} = {1 << bits} keys)")
        
        target_effective_val = random.randint(0, (1 << bits) - 1)
        target_key = create_des_key(target_effective_val, bits)
        print(f"    Generated Key (integer view): {target_key}")
        
        ct = des_encrypt_block(pt, target_key, rounds)
        
        print("    Running Brute Force Attack...")
        found_key, duration = brute_force_attack(pt, ct, bits, rounds)
        
        if found_key is not None:
            print(f"    [SUCCESS] Key recovered: {found_key}")
            print(f"    [TIME] Time Taken: {duration:.4f} seconds")
        else:
            print("    [FAIL] Key not found.")

if __name__ == "__main__":
    run_simulation()
