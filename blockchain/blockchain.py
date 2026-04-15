import hashlib
import time

class Blockchain:
    def __init__(self):
        self.chain = []
        self.create_block("GENESIS", "0")

    def create_block(self, data, previous_hash):
        block = {
            "index": len(self.chain) + 1,
            "timestamp": time.time(),
            "data": data,
            "previous_hash": previous_hash,
            "hash": self.hash_block(data, previous_hash)
        }
        self.chain.append(block)

    def hash_block(self, data, previous_hash):
        value = str(data) + previous_hash
        return hashlib.sha256(value.encode()).hexdigest()

    def get_last_block(self):
        return self.chain[-1]
