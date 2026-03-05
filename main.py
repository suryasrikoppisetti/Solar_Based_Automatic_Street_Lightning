#!/usr/bin/env python3
"""
Solar Street Light ML Pipeline
Runs all steps: validate → build → train → predict
"""

import sys
import os

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from step_01_validate_raw import main as validate_raw
from step_02_build_dataset import main as build_dataset
from step_03_train_model import main as train_model
from step_04_predict import main as make_predictions


def main():
    """Execute the full ML pipeline."""
    print("=" * 60)
    print("Solar Street Light ML Pipeline")
    print("=" * 60)
    
    try:
        print("\n[1/4] Validating raw data...")
        validate_raw()
        
        print("\n[2/4] Building feature dataset...")
        build_dataset()
        
        print("\n[3/4] Training RandomForest model...")
        train_model()
        
        print("\n[4/4] Making sample predictions...")
        make_predictions()
        
        print("\n" + "=" * 60)
        print("Pipeline completed successfully!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\nError during pipeline execution: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
