import os
import tensorflow as tf
from sklearn.model_selection import train_test_split

def prepare_plantvillage_dataset(data_dir, img_size=(256, 256), batch_size=32):
    """
    Prepare PlantVillage dataset for training
    
    Expected structure:
    data/
    ├── Potato___Early_Blight/
    ├── Potato___Late_Blight/
    ├── Potato___healthy/
    └── ...
    """
    
    # Create dataset from directory
    dataset = tf.keras.utils.image_dataset_from_directory(
        data_dir,
        image_size=img_size,
        batch_size=batch_size,
        validation_split=0.2,
        subset="training",
        seed=123
    )
    
    val_dataset = tf.keras.utils.image_dataset_from_directory(
        data_dir,
        image_size=img_size,
        batch_size=batch_size,
        validation_split=0.2,
        subset="validation",
        seed=123
    )
    
    # Normalize pixel values
    normalization_layer = tf.keras.layers.Rescaling(1./255)
    dataset = dataset.map(lambda x, y: (normalization_layer(x), y))
    val_dataset = val_dataset.map(lambda x, y: (normalization_layer(x), y))
    
    # Performance optimization
    AUTOTUNE = tf.data.AUTOTUNE
    dataset = dataset.cache().prefetch(buffer_size=AUTOTUNE)
    val_dataset = val_dataset.cache().prefetch(buffer_size=AUTOTUNE)
    
    return dataset, val_dataset

def download_plantvillage():
    """
    Instructions to download PlantVillage dataset
    """
    print("""
    To download PlantVillage dataset:
    
    1. Go to Kaggle: https://www.kaggle.com/datasets/arjuntejaswi/plant-village
    2. Download the dataset
    3. Extract to: ai-model/data/PlantVillage/
    4. Run this script to prepare the data
    """)

if __name__ == "__main__":
    data_path = "data/PlantVillage"
    
    if not os.path.exists(data_path):
        download_plantvillage()
    else:
        train_ds, val_ds = prepare_plantvillage_dataset(data_path)
        print(f"Training dataset: {train_ds}")
        print(f"Validation dataset: {val_ds}")
        print("Dataset prepared successfully!")