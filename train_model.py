import tensorflow as tf
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.models import Model
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.optimizers import Adam
import os

def build_and_train_model(dataset_dir, batch_size=32, epochs=10, steps_per_epoch=None, validation_steps=None):
    """
    Builds and trains a Transfer Learning model using MobileNetV2 for Food-101.
    """

    # 1. Data Preparation (Data Augmentation)
    train_datagen = ImageDataGenerator(
        preprocessing_function=tf.keras.applications.mobilenet_v2.preprocess_input,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        horizontal_flip=True,
        validation_split=0.2
    )

    # Load Train Data
    train_generator = train_datagen.flow_from_directory(
        dataset_dir,
        target_size=(224, 224),
        batch_size=batch_size,
        class_mode='categorical',
        subset='training'
    )

    # Load Validation Data
    validation_generator = train_datagen.flow_from_directory(
        dataset_dir,
        target_size=(224, 224),
        batch_size=batch_size,
        class_mode='categorical',
        subset='validation'
    )

    num_classes = len(train_generator.class_indices) # Dynamic class count

    # 2. Model Architecture
    base_model = MobileNetV2(weights='imagenet', include_top=False, input_shape=(224, 224, 3))
    base_model.trainable = False

    x = base_model.output
    x = GlobalAveragePooling2D()(x)
    x = Dropout(0.2)(x)
    predictions = Dense(num_classes, activation='softmax')(x)

    model = Model(inputs=base_model.input, outputs=predictions)

    model.compile(optimizer=Adam(learning_rate=0.0001),
                  loss='categorical_crossentropy',
                  metrics=['accuracy'])

    print(model.summary())

    # Determine steps
    if steps_per_epoch is None:
        steps_per_epoch = train_generator.samples // batch_size
    if validation_steps is None:
        validation_steps = validation_generator.samples // batch_size

    # 4. Training
    print(f"Starting training for {epochs} epochs...")
    history = model.fit(
        train_generator,
        steps_per_epoch=steps_per_epoch,
        validation_data=validation_generator,
        validation_steps=validation_steps,
        epochs=epochs
    )

    # 5. Fine-Tuning (Optional but Recommended)
    # Unfreeze the last few layers of the base model for better accuracy
    print("Starting Fine-Tuning...")
    base_model.trainable = True
    # Freeze all layers except the top 20
    for layer in base_model.layers[:-20]:
        layer.trainable = False
        
    # Recompile with a very low learning rate
    model.compile(optimizer=Adam(learning_rate=1e-5),
                  loss='categorical_crossentropy',
                  metrics=['accuracy'])
                  
    history_fine = model.fit(
        train_generator,
        steps_per_epoch=train_generator.samples // batch_size,
        validation_data=validation_generator,
        validation_steps=validation_generator.samples // batch_size,
        epochs=5 # Review fine-tuning epochs
    )

    # 6. Save Model
    model.save('nutrivision_food101_mobilenetv2.h5')
    print("Model saved to nutrivision_food101_mobilenetv2.h5")
    
    # Save class indices for mapping later
    import json
    class_indices = train_generator.class_indices # {'apple_pie': 0, ...}
    # Invert to map ID to Label: {0: 'apple_pie'}
    label_map = {v: k for k, v in class_indices.items()}
    with open('food_labels.json', 'w') as f:
        json.dump(label_map, f)
    print("Saved food_labels.json")

if __name__ == "__main__":
    # Auto-detect dataset path
    possible_paths = [
        '../archive/images',
        './food-101/images',
        'C:/Users/tanis/Desktop/AIML/archive/images'
    ]
    
    dataset_path = None
    for path in possible_paths:
        if os.path.exists(path):
            dataset_path = path
            break
            
    if dataset_path:
        print(f"Found dataset at: {dataset_path}")
        # Run a quick training session
        build_and_train_model(
            dataset_dir=dataset_path,
            batch_size=16,
            epochs=5
        )
    else:
        print("Error: Food-101 dataset not found. Please ensure 'archive/images' exists relative to this script.")
