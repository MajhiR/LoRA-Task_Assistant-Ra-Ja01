import json
import os
from pathlib import Path


def create_training_data():
    print(" Training data already prepared:")
    print("  Files: data/training/train.jsonl  (10 examples)")
    print("       data/validation/val.jsonl  (1 example)")


    #Verify file exist

    if os.path.exists("data/taining/train.jsonl"):
        with open ("data/training/train.jsonl") as f:
            examples = (1 for _ in f)
        print(f" Found {examples} training examples")
    else:
        print(" Missing data/training/train.jsonl")
        return False
    
    return True

if __name__ == "__main__":
    print("="*60)
    print("LO-RA DATA PREPARATION")
    print("="*60)

    success = create_training_data()
    if success:
        print("\n DATA READY! Run: python scripts/02_train_lora.py")
    else:
        print("\n Fix data files first!")