import os
from train_model import build_and_train_model

# Path to the Food-101 images directory
# We found it in ../archive/images
dataset_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "archive", "images"))

print(f"Looking for dataset at: {dataset_path}")

if not os.path.exists(dataset_path):
    print("Error: Dataset directory not found.")
else:
    print("Dataset found. Starting fast training (demo mode)...")
    # Run for 1 epoch with limited steps just to verify pipeline and generate files
    build_and_train_model(
        dataset_dir=dataset_path,
        batch_size=16,
        epochs=1, 
        steps_per_epoch=10, # Run only 10 batches per epoch for speed
        validation_steps=5 
    )
    print("Training Complete. Model saved.")
