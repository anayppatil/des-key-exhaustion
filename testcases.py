import random
import time
from attack import brute_force_attack
from des import des_encrypt_block, des_decrypt_block

def create_des_key(effective_val, n_bits):
    """
    Creates a full 64-bit DES key by spreading n_bits of effective_val.
    """
    key = 0
    bit_pos_in_key = 1
    for i in range(n_bits):
        bit = (effective_val >> i) & 1
        key |= (bit << bit_pos_in_key)
        bit_pos_in_key += 1
        if bit_pos_in_key % 8 == 0:
            bit_pos_in_key += 1
    return key

def run_tests(n=25, bits=16):
    print(f"--- Running {n} Automated Test Cases (Bit Size: {bits}) ---")
    success = 0
    total_time = 0

    for i in range(n):
        pt = random.randint(1, 0xFFFFFFFFFFFFFFFF)
        effective_val = random.randint(0, (1 << bits) - 1)
        key = create_des_key(effective_val, bits)

        ct = des_encrypt_block(pt, key, rounds=4)

        found_key, duration = brute_force_attack(pt, ct, create_des_key, bits, rounds=4)
        total_time += duration

        if found_key is not None:
            # verify it actually decrypts
            dec_check = des_decrypt_block(ct, found_key, rounds=4)
            if dec_check == pt:
                print(f"[+] Test {i+1}/{n}: SUCCESS (Time: {duration:.4f}s)")
                success += 1
            else:
                print(f"[-] Test {i+1}/{n}: FAILED (False positive)")
        else:
            print(f"[-] Test {i+1}/{n}: FAILED (Not found)")

    rate = (success / n) * 100
    print(f"--- Overall Success Rate: {rate:.2f}% ---")
    print(f"--- Average Attack Time: {total_time/n:.4f}s ---")
    return rate

if __name__ == "__main__":
    run_tests()