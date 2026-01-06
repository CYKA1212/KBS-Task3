import hashlib
import time
class Block:
    def __init__(self, index, timestamp, data, prev_hash, nonce=0):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.prev_hash = prev_hash
        self.nonce = nonce
    @property
    def hash(self):
        data_to_hash="{}{}{}{}{}".format(self.index, self.timestamp, self.data, self.prev_hash, self.nonce)
        return hashlib.sha256(data_to_hash.encode()).hexdigest()
    
class Blockchain:
    def __init__(self):
        self.chain = []
        self.create_genesis_block()
        self.pending_transactions = []

    def create_genesis_block(self):
        genesis_block = Block(0, time.time(), "Genesis Block", "0")
        self.chain.append(genesis_block)

    def transaction(self, sender, receiver, amount):
        transaction = {
            'sender': sender,
            'receiver': receiver,
            'amount': amount
        }
        self.pending_transactions.append(transaction)
        return (len(self.chain), len(self.pending_transactions) - 1)

    def add_block(self, prev_hash,timestamp, data):
        index = len(self.chain)
        timestamp = time.time()
        data=self.pending_transactions
        self.pending_transactions = []
        new_block = Block(index, timestamp, prev_hash, data)
        self.chain.append(new_block)

    def isValid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]
            if current.prev_hash != previous.hash:
                return False
        return True
