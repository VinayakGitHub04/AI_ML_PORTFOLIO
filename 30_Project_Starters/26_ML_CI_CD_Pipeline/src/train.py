"""Starter training script."""
import argparse
import yaml
import os

def train(config):
    print("Training with config:", config)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--config', type=str, default='config.yml')
    args = parser.parse_args()
    cfg = {}
    if os.path.exists(args.config):
        import yaml
        with open(args.config) as f:
            cfg = yaml.safe_load(f)
    train(cfg)
