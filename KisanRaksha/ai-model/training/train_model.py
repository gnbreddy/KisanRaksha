import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.applications import MobileNetV2
import numpy as np

def create_model(num_classes=3, input_shape=(256, 256, 3)):
    """
    Create a MobileNetV2-based model for crop disease detection
    Optimized for mobile deployment
    """
    base_model = MobileNetV2(
        input_shape=input_shape,
        include_top=False,
        weights='imagenet'
    )
    
    # Freeze base model layers
    base_model.trainable = False
    
    model = models.Sequential([
        base_model,
        layers.GlobalAveragePooling2D(),
        layers.Dropout(0.2),
        layers.Dense(128, activation='relu'),
        layers.Dropout(0.2),
        layers.Dense(num_classes, activation='softmax')
    ])
    
    model.compile(
        optimizer='adam',
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    
    return model

def preprocess_image(image_path):
    """Preprocess image for model prediction"""
    image = tf.io.read_file(image_path)
    image = tf.image.decode_image(image, channels=3)
    image = tf.image.resize(image, [256, 256])
    image = tf.cast(image, tf.float32) / 255.0
    return image

if __name__ == "__main__":
    # Create and compile model
    model = create_model()
    print("Model created successfully!")
    print(model.summary())
    
    # TODO: Add training code here
    # model.fit(train_dataset, epochs=10, validation_data=val_dataset)
    # model.save("models/crop_disease_model.h5")