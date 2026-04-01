import time
import random

def rekey(key):
    return key ^ random.randint(1, 2**16)

def iteration_delay():
    # Adjusted for realistic GUI demonstration time (~13s delay for 65k keys)
    time.sleep(0.0002)

class RateLimiter:
    def __init__(self, limit=5000):
        self.limit = limit
        self.counter = 0
        self.start = time.time()

    def check(self):
        self.counter += 1
        if self.counter >= self.limit:
            elapsed = time.time() - self.start
            if elapsed < 1:
                time.sleep(1 - elapsed)
            self.counter = 0
            self.start = time.time()