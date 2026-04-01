import time
from des import des_decrypt_block

def brute_force_attack(pt, ct, create_key_func, n_bits, rounds=4, progress_callback=None, use_delay=False, use_rate_limit=False):

    start = time.time()
    max_key = 1 << n_bits
    
    rate_limiter = None
    if use_rate_limit:
        from defences import RateLimiter
        rate_limiter = RateLimiter(limit=5000)

    for guess in range(max_key):
        
        if progress_callback and guess % 500 == 0:
            # progress_callback can optionally return a new ciphertext 
            # to simulate the target server rekeying mid-attack
            new_ct = progress_callback(guess, max_key, start)
            if new_ct is not None:
                ct = new_ct

        if use_delay:
            from defences import iteration_delay
            iteration_delay()
            
        if use_rate_limit and rate_limiter:
            rate_limiter.check()

        key = create_key_func(guess, n_bits)
        dec = des_decrypt_block(ct, key, rounds)

        if dec == pt:
            if progress_callback:
                progress_callback(max_key, max_key, start)
            return key, time.time() - start

    if progress_callback:
        progress_callback(max_key, max_key, start)
    return None, time.time() - start