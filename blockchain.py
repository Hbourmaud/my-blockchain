import hashlib
import json
from time import time

class BlockChain:
    def __init__(self):
        self.current_transactions = []
        self.chain = []

        self.new_block(previous_hash = 1, proof=100)

    def new_block(self, proof, previous_hash=None):
        block = {
            'index': len(self.chain) + 1,
            'timestamp': time(),
            'transactions': self.current_transactions,
            'proof': proof,
            'previous_hash': previous_hash or self.hash(self.chain[-1]),
        }

        self.current_transactions = []
        self.chain.append(block)

        return block
    
    def new_transaction(self, sender, recipient, amount):
        self.current_transactions.append({
            'sender': sender,
            'recipient': recipient,
            'amount': amount,
        })

        return self.last_block['index'] + 1
    
    def proof_of_work(self, last_block):
        last_proof = last_block['proof']
        last_hash = self.hash(last_block)
        proof = 0

        while self.valid_proof(last_proof, proof, last_hash) is False:
            proof += 1

        return proof
    
    def valid_chain(self, chain):
        last_block = chain[0]
        current_index = 1

        while current_index < len(chain):
            block = chain[current_index]

            if block['previous_hash'] != self.hash(last_block) or not self.valid_proof(last_block['proof'], block['proof'], self.hash(last_block)):
                return False
            
            last_block = block
            current_index += 1

        return True
    
    def mine(self, miner_address):
        last_block = self.last_block
        proof = self.proof_of_work(last_block)

        blockchain.new_transaction(
            sender="0",
            recipient=miner_address,
            amount=1,
        )

        previous_hash = self.hash(last_block)
        block = self.new_block(proof, previous_hash)

        return block

    def full_chain(self):
        return {
            'chain': self.chain,
            'length': len(self.chain),
        }
    
    @staticmethod
    def hash(block):
        block_string = json.dumps(block, sort_keys=True).encode()
        
        return hashlib.sha256(block_string).hexdigest()
    
    @staticmethod
    def valid_proof(last_proof, proof, last_hash):
        guess = f'{last_proof}{proof}{last_hash}'.encode()
        guess_hash = hashlib.sha256(guess).hexdigest()

        return guess_hash[:4] == "0000"
    
    @property
    def last_block(self):
        return self.chain[-1]
    


if __name__ == "__main__":
    blockchain = BlockChain()

    # Transactions
    blockchain.new_transaction("Alice", "Bob", 50)
    blockchain.new_transaction("Bob", "Charlie", 25)

    # Mine Block
    block = blockchain.mine("Miner1")

    print("Block mined:")
    print(json.dumps(block, indent=4))

    print("\nFull Blockchain:")
    print(json.dumps(blockchain.full_chain(), indent=4))

    # Validate chain
    print("\nIs blockchain valid?")
    print(blockchain.valid_chain(blockchain.chain))