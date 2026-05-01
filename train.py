"""
==========================================================================
  AI-Based Medicinal Plant Leaf Detection - Training Pipeline
  Models: MobileNetV2 (lightweight) vs EfficientNetB0 (high accuracy)
  Author: Final Year Project Team
  
  SAFETY:
    - Trains ONE model at a time (never simultaneous)
    - Saves checkpoint after EACH epoch
    - Resumes training if interrupted
    - Low batch size to avoid crashes
    - Generates all graphs AFTER training
==========================================================================
"""

import os
import sys
import io

# Fix Windows encoding issue (cp1252 → UTF-8)
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

import json
import time
import pickle
import logging
import subprocess
import webbrowser
import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.applications import MobileNetV2, EfficientNetB0
from tensorflow.keras.callbacks import (
    EarlyStopping, ModelCheckpoint, ReduceLROnPlateau, CSVLogger, Callback
)
from sklearn.utils.class_weight import compute_class_weight
from sklearn.metrics import (
    classification_report, confusion_matrix, accuracy_score,
    precision_score, recall_score, f1_score
)
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

# ======================== CONFIGURATION ========================
PROJECT_DIR  = os.path.dirname(os.path.abspath(__file__))
DATASET_PATH = os.path.join(PROJECT_DIR, "Medicinal plant dataset")
MODELS_DIR   = os.path.join(PROJECT_DIR, "models")
GRAPHS_DIR   = os.path.join(PROJECT_DIR, "outputs", "graphs")
OUTPUTS_DIR  = os.path.join(PROJECT_DIR, "outputs")
LOGS_DIR     = os.path.join(PROJECT_DIR, "logs")

# Training hyperparameters (SAFE MODE)
IMG_SIZE    = 224
BATCH_SIZE  = 8          # LOW LOAD - safe for limited hardware
EPOCHS      = 10         # Start small
OPTIMIZER   = 'adam'
LOSS        = 'categorical_crossentropy'
INITIAL_LR  = 1e-3
FINETUNE_LR = 1e-5
TRAIN_SPLIT = 0.80
SEED        = 42

for d in [MODELS_DIR, GRAPHS_DIR, OUTPUTS_DIR, LOGS_DIR]:
    os.makedirs(d, exist_ok=True)


# ======================== LOGGING SETUP ========================
def setup_logging(timestamp):
    log_file = os.path.join(LOGS_DIR, f"training_{timestamp}.log")
    logger = logging.getLogger("PlantTrainer")
    logger.setLevel(logging.INFO)
    logger.handlers.clear()
    fh = logging.FileHandler(log_file, encoding='utf-8')
    fh.setFormatter(logging.Formatter('%(asctime)s | %(levelname)s | %(message)s'))
    ch = logging.StreamHandler(sys.stdout)
    ch.setFormatter(logging.Formatter('%(message)s'))
    logger.addHandler(fh)
    logger.addHandler(ch)
    return logger


# ======================== SYSTEM CHECK ========================
def check_system(logger):
    """Check system load before training."""
    import psutil
    cpu = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory()
    logger.info(f"System Check: CPU={cpu}% | RAM={mem.percent}% ({mem.available/1e9:.1f}GB free)")
    
    if mem.percent > 90:
        logger.warning("HIGH MEMORY USAGE! Reducing batch size to 4.")
        return 4
    if cpu > 85:
        logger.warning("HIGH CPU USAGE! Consider closing other apps.")
    return BATCH_SIZE


# ======================== PER-EPOCH SAVER CALLBACK ========================
class EpochSaver(Callback):
    """Saves checkpoint + metrics after EACH epoch for crash recovery."""
    
    def __init__(self, arch_name, save_dir, logger):
        super().__init__()
        self.arch = arch_name
        self.save_dir = save_dir
        self.log = logger
        self.epoch_metrics = []
    
    def on_epoch_end(self, epoch, logs=None):
        logs = logs or {}
        # Save checkpoint
        ckpt_path = os.path.join(self.save_dir, f"checkpoint_{self.arch}_epoch_{epoch+1}.keras")
        self.model.save(ckpt_path)
        
        # Save metrics
        metric_entry = {
            'epoch': epoch + 1,
            'train_accuracy': float(logs.get('accuracy', 0)),
            'val_accuracy': float(logs.get('val_accuracy', 0)),
            'train_loss': float(logs.get('loss', 0)),
            'val_loss': float(logs.get('val_loss', 0)),
        }
        self.epoch_metrics.append(metric_entry)
        
        # Save progress JSON
        progress_path = os.path.join(self.save_dir, f"progress_{self.arch}.json")
        with open(progress_path, 'w') as f:
            json.dump({'completed_epochs': epoch + 1, 'metrics': self.epoch_metrics}, f, indent=2)
        
        self.log.info(
            f"  [SAVED] Epoch {epoch+1}: "
            f"train_acc={metric_entry['train_accuracy']:.4f} | "
            f"val_acc={metric_entry['val_accuracy']:.4f} | "
            f"train_loss={metric_entry['train_loss']:.4f} | "
            f"val_loss={metric_entry['val_loss']:.4f}"
        )


# ======================== DATA PIPELINE ========================
class DataPipeline:
    """Handles loading, splitting, and augmenting the dataset."""

    def __init__(self, dataset_path, img_size, batch_size, train_split, seed, logger):
        self.dataset_path = dataset_path
        self.img_size = img_size
        self.batch_size = batch_size
        self.train_split = train_split
        self.seed = seed
        self.log = logger
        self._validate_dataset()
        self.class_names = sorted([
            d for d in os.listdir(dataset_path)
            if os.path.isdir(os.path.join(dataset_path, d))
        ])
        self.num_classes = len(self.class_names)
        self.class_to_idx = {name: i for i, name in enumerate(self.class_names)}
        self.idx_to_class = {i: name for i, name in enumerate(self.class_names)}

    def _validate_dataset(self):
        if not os.path.exists(self.dataset_path):
            raise FileNotFoundError(f"Dataset not found: {self.dataset_path}")

    def build(self):
        self.log.info("=" * 60)
        self.log.info("DATA PIPELINE: Loading & Preparing Dataset")
        self.log.info("=" * 60)

        paths, labels = [], []
        for cls in self.class_names:
            cls_dir = os.path.join(self.dataset_path, cls)
            for fname in os.listdir(cls_dir):
                if fname.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.tiff')):
                    paths.append(os.path.join(cls_dir, fname))
                    labels.append(self.class_to_idx[cls])

        paths = np.array(paths)
        labels = np.array(labels)

        self.log.info(f"Total images: {len(paths)} across {self.num_classes} classes")
        unique, counts = np.unique(labels, return_counts=True)
        for u, c in zip(unique, counts):
            self.log.info(f"  {self.idx_to_class[u]:20s}: {c} images")

        # Shuffle deterministically
        rng = np.random.RandomState(self.seed)
        idx = rng.permutation(len(paths))
        paths, labels = paths[idx], labels[idx]

        # Split
        split_idx = int(self.train_split * len(paths))
        self.train_paths, self.val_paths = paths[:split_idx], paths[split_idx:]
        self.train_labels, self.val_labels = labels[:split_idx], labels[split_idx:]

        self.log.info(f"Train: {len(self.train_paths)} | Val: {len(self.val_paths)}")

        # Class weights for imbalance
        cw = compute_class_weight('balanced', classes=np.unique(labels), y=labels)
        self.class_weights = {i: w for i, w in enumerate(cw)}

        # Convert labels to one-hot (categorical_crossentropy)
        self.train_labels_onehot = keras.utils.to_categorical(self.train_labels, self.num_classes)
        self.val_labels_onehot = keras.utils.to_categorical(self.val_labels, self.num_classes)

        # Build tf.data datasets
        self.train_ds = self._make_dataset(self.train_paths, self.train_labels_onehot, augment=True)
        self.val_ds   = self._make_dataset(self.val_paths, self.val_labels_onehot, augment=False)

        self.log.info("Data pipeline ready.\n")
        return self

    def _load_image(self, path, label):
        raw = tf.io.read_file(path)
        img = tf.image.decode_image(raw, channels=3, expand_animations=False)
        img = tf.image.resize(img, [self.img_size, self.img_size])
        img = tf.cast(img, tf.float32) / 255.0
        return img, label

    @staticmethod
    def _augment(img, label):
        img = tf.image.random_flip_left_right(img)
        img = tf.image.random_brightness(img, 0.15)
        img = tf.image.random_contrast(img, 0.85, 1.15)
        img = tf.clip_by_value(img, 0.0, 1.0)
        return img, label

    def _make_dataset(self, paths, labels, augment=False):
        ds = tf.data.Dataset.from_tensor_slices((paths, labels))
        ds = ds.map(self._load_image, num_parallel_calls=tf.data.AUTOTUNE)
        if augment:
            ds = ds.map(self._augment, num_parallel_calls=tf.data.AUTOTUNE)
        ds = ds.batch(self.batch_size).prefetch(tf.data.AUTOTUNE)
        return ds

    def save_class_indices(self, timestamp):
        path = os.path.join(MODELS_DIR, f"class_indices_{timestamp}.pkl")
        with open(path, 'wb') as f:
            pickle.dump(self.class_to_idx, f)
        self.log.info(f"Class indices saved: {path}")
        return path


# ======================== MODEL BUILDER ========================
class ModelFactory:
    """Creates MobileNetV2 or EfficientNetB0 transfer-learning models."""

    @staticmethod
    def build(architecture, num_classes, img_size):
        input_shape = (img_size, img_size, 3)
        if architecture == 'MobileNetV2':
            base = MobileNetV2(weights='imagenet', include_top=False, input_shape=input_shape)
        elif architecture == 'EfficientNetB0':
            base = EfficientNetB0(weights='imagenet', include_top=False, input_shape=input_shape)
        else:
            raise ValueError(f"Unknown architecture: {architecture}")

        base.trainable = False

        inputs  = keras.Input(shape=input_shape)
        
        # EfficientNetB0 expects 0-255 range (has internal normalization)
        # Our pipeline outputs 0-1, so rescale back to 0-255 for EfficientNet
        if architecture == 'EfficientNetB0':
            x = layers.Rescaling(255.0)(inputs)
            x = base(x, training=False)
        else:
            x = base(inputs, training=False)
        
        x = layers.GlobalAveragePooling2D()(x)
        x = layers.BatchNormalization()(x)
        x = layers.Dense(512, activation='relu', kernel_regularizer=keras.regularizers.l2(1e-4))(x)
        x = layers.Dropout(0.4)(x)
        x = layers.Dense(256, activation='relu', kernel_regularizer=keras.regularizers.l2(1e-4))(x)
        x = layers.Dropout(0.3)(x)
        outputs = layers.Dense(num_classes, activation='softmax')(x)

        model = keras.Model(inputs, outputs, name=architecture)
        return model, base


# ======================== TRAINER ========================
class Trainer:
    """Trains a single model with SAFE MODE: per-epoch saves, resume support."""

    def __init__(self, model, base_model, arch_name, data_pipeline, timestamp, logger):
        self.model = model
        self.base = base_model
        self.arch = arch_name
        self.dp = data_pipeline
        self.ts = timestamp
        self.log = logger

    def _check_resume(self):
        """Check if we can resume from a previous checkpoint."""
        progress_path = os.path.join(MODELS_DIR, f"progress_{self.arch}.json")
        if os.path.exists(progress_path):
            with open(progress_path, 'r') as f:
                progress = json.load(f)
            completed = progress.get('completed_epochs', 0)
            if completed > 0:
                ckpt = os.path.join(MODELS_DIR, f"checkpoint_{self.arch}_epoch_{completed}.keras")
                if os.path.exists(ckpt):
                    self.log.info(f"RESUME: Found checkpoint at epoch {completed} for {self.arch}")
                    self.model = keras.models.load_model(ckpt)
                    return completed, progress.get('metrics', [])
        return 0, []

    def train(self):
        self.log.info("=" * 60)
        self.log.info(f"TRAINING: {self.arch} (SAFE MODE)")
        self.log.info(f"  Batch Size: {self.dp.batch_size} | Epochs: {EPOCHS}")
        self.log.info(f"  Optimizer: Adam | Loss: categorical_crossentropy")
        self.log.info("=" * 60)

        # Check for resume
        start_epoch, prev_metrics = self._check_resume()
        remaining_epochs = EPOCHS - start_epoch

        if remaining_epochs <= 0:
            self.log.info(f"{self.arch} already trained for {EPOCHS} epochs. Skipping.")
            return self._load_saved_history(), 0.0

        # ---- Phase 1: Feature Extraction ----
        phase1_epochs = min(remaining_epochs, EPOCHS)
        self.log.info(f"\nPhase 1: Feature Extraction ({phase1_epochs} epochs, lr={INITIAL_LR})")

        self.model.compile(
            optimizer=keras.optimizers.Adam(learning_rate=INITIAL_LR),
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )

        # Epoch saver callback (CRITICAL)
        epoch_saver = EpochSaver(self.arch, MODELS_DIR, self.log)
        epoch_saver.epoch_metrics = prev_metrics.copy()

        csv_log_path = os.path.join(LOGS_DIR, f"{self.arch}_training_{self.ts}.csv")
        callbacks = [
            EarlyStopping(monitor='val_loss', patience=4, restore_best_weights=True, verbose=1),
            ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=2, min_lr=1e-7, verbose=1),
            ModelCheckpoint(
                os.path.join(MODELS_DIR, f"best_{self.arch}_{self.ts}.keras"),
                monitor='val_accuracy', save_best_only=True, verbose=0
            ),
            CSVLogger(csv_log_path),
            epoch_saver
        ]

        t0 = time.time()
        h1 = self.model.fit(
            self.dp.train_ds,
            validation_data=self.dp.val_ds,
            epochs=phase1_epochs,
            initial_epoch=start_epoch,
            callbacks=callbacks,
            class_weight=self.dp.class_weights,
            verbose=2
        )
        p1_time = time.time() - t0
        self.log.info(f"Phase 1 completed in {p1_time:.1f}s")

        # ---- Phase 2: Fine-Tuning (unfreeze top 40% layers) ----
        self.log.info(f"\nPhase 2: Fine-Tuning (5 extra epochs, lr={FINETUNE_LR})")
        self.base.trainable = True
        freeze_until = int(len(self.base.layers) * 0.6)
        for layer in self.base.layers[:freeze_until]:
            layer.trainable = False
        trainable_count = sum(1 for l in self.base.layers if l.trainable)
        self.log.info(f"  Unfrozen {trainable_count}/{len(self.base.layers)} base layers")

        self.model.compile(
            optimizer=keras.optimizers.Adam(learning_rate=FINETUNE_LR),
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )

        ft_saver = EpochSaver(f"{self.arch}_finetune", MODELS_DIR, self.log)
        csv_log_path2 = os.path.join(LOGS_DIR, f"{self.arch}_finetune_{self.ts}.csv")
        callbacks_p2 = [
            EarlyStopping(monitor='val_loss', patience=3, restore_best_weights=True, verbose=1),
            ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=1, min_lr=1e-8, verbose=1),
            ModelCheckpoint(
                os.path.join(MODELS_DIR, f"best_{self.arch}_finetuned_{self.ts}.keras"),
                monitor='val_accuracy', save_best_only=True, verbose=0
            ),
            CSVLogger(csv_log_path2),
            ft_saver
        ]

        t1 = time.time()
        h2 = self.model.fit(
            self.dp.train_ds,
            validation_data=self.dp.val_ds,
            epochs=5,
            callbacks=callbacks_p2,
            class_weight=self.dp.class_weights,
            verbose=2
        )
        p2_time = time.time() - t1
        self.log.info(f"Phase 2 completed in {p2_time:.1f}s")

        # Merge histories
        history = {}
        for k in h1.history:
            history[k] = h1.history[k] + h2.history.get(k, [])

        total_time = p1_time + p2_time
        self.log.info(f"Total training time for {self.arch}: {total_time:.1f}s\n")

        return history, total_time

    def _load_saved_history(self):
        """Load previously saved history if training was already complete."""
        hist_path = os.path.join(PROJECT_DIR, f"training_history_{self.arch.lower()}.json")
        if os.path.exists(hist_path):
            with open(hist_path, 'r') as f:
                return json.load(f)
        return {'accuracy': [], 'val_accuracy': [], 'loss': [], 'val_loss': []}

    def save_final_model(self):
        # Save as .keras (native format — always works)
        keras_path = os.path.join(MODELS_DIR, f"final_{self.arch}_{self.ts}.keras")
        self.model.save(keras_path)
        self.log.info(f"Final model saved (.keras): {keras_path}")
        
        # Try saving as .h5 for compatibility
        try:
            h5_path = os.path.join(MODELS_DIR, f"final_{self.arch}_{self.ts}.h5")
            self.model.save(h5_path)
            self.log.info(f"Final model saved (.h5): {h5_path}")
        except Exception:
            self.log.info(f"Note: .h5 format not supported for {self.arch}, using .keras only")
        
        return keras_path


# ======================== EVALUATOR ========================
class Evaluator:
    """Evaluates models, generates reports, confusion matrices, and plots."""

    def __init__(self, data_pipeline, logger, timestamp):
        self.dp = data_pipeline
        self.log = logger
        self.ts = timestamp

    def evaluate(self, model, arch_name):
        self.log.info("=" * 60)
        self.log.info(f"EVALUATION: {arch_name}")
        self.log.info("=" * 60)

        # Predictions
        y_true = self.dp.val_labels
        y_pred_probs = model.predict(self.dp.val_ds, verbose=0)
        y_pred = np.argmax(y_pred_probs, axis=1)

        # Truncate y_true to match predictions (batch padding)
        y_true = y_true[:len(y_pred)]

        # Core metrics
        acc  = accuracy_score(y_true, y_pred)
        prec = precision_score(y_true, y_pred, average='weighted', zero_division=0)
        rec  = recall_score(y_true, y_pred, average='weighted', zero_division=0)
        f1   = f1_score(y_true, y_pred, average='weighted', zero_division=0)
        loss_val = model.evaluate(self.dp.val_ds, verbose=0)

        self.log.info(f"  Accuracy:  {acc:.4f}")
        self.log.info(f"  Precision: {prec:.4f}")
        self.log.info(f"  Recall:    {rec:.4f}")
        self.log.info(f"  F1 Score:  {f1:.4f}")
        self.log.info(f"  Val Loss:  {loss_val[0]:.4f}")

        # Classification report
        report = classification_report(
            y_true, y_pred,
            target_names=self.dp.class_names,
            zero_division=0
        )
        self.log.info(f"\nClassification Report:\n{report}")
        report_path = os.path.join(LOGS_DIR, f"classification_report_{arch_name}_{self.ts}.txt")
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(f"Classification Report - {arch_name}\n{'='*50}\n\n{report}")
        self.log.info(f"Report saved: {report_path}")

        # Confusion matrix
        self._plot_confusion_matrix(y_true, y_pred, arch_name)

        metrics = {
            'accuracy': float(acc),
            'precision': float(prec),
            'recall': float(rec),
            'f1_score': float(f1),
            'val_loss': float(loss_val[0])
        }
        return metrics

    def _plot_confusion_matrix(self, y_true, y_pred, arch_name):
        cm = confusion_matrix(y_true, y_pred)
        fig, ax = plt.subplots(figsize=(22, 20))
        sns.heatmap(
            cm, annot=True, fmt='d', cmap='Blues',
            xticklabels=self.dp.class_names,
            yticklabels=self.dp.class_names,
            ax=ax, linewidths=0.5
        )
        ax.set_title(f'Confusion Matrix: {arch_name}', fontsize=18, fontweight='bold')
        ax.set_ylabel('Actual', fontsize=14)
        ax.set_xlabel('Predicted', fontsize=14)
        plt.xticks(rotation=45, ha='right', fontsize=8)
        plt.yticks(rotation=0, fontsize=8)
        plt.tight_layout()
        
        # Save in outputs/graphs AND outputs root
        path1 = os.path.join(GRAPHS_DIR, f"confusion_matrix_{arch_name}_{self.ts}.png")
        path2 = os.path.join(OUTPUTS_DIR, f"confusion_matrix_{arch_name}.png")
        fig.savefig(path1, dpi=150, bbox_inches='tight')
        fig.savefig(path2, dpi=150, bbox_inches='tight')
        plt.close(fig)
        self.log.info(f"Confusion matrix saved: {path1}")

    @staticmethod
    def plot_training_history(history, arch_name, timestamp):
        """Accuracy vs Epoch + Loss vs Epoch line graphs."""
        fig, axes = plt.subplots(1, 2, figsize=(16, 6))

        epochs = range(1, len(history['accuracy']) + 1)

        # Accuracy
        axes[0].plot(epochs, history['accuracy'], 'b-o', label='Train Accuracy', linewidth=2, markersize=5)
        axes[0].plot(epochs, history['val_accuracy'], 'r-s', label='Val Accuracy', linewidth=2, markersize=5)
        axes[0].set_title(f'{arch_name} — Accuracy vs Epoch', fontsize=15, fontweight='bold')
        axes[0].set_xlabel('Epoch', fontsize=12)
        axes[0].set_ylabel('Accuracy', fontsize=12)
        axes[0].legend(fontsize=11)
        axes[0].grid(True, alpha=0.3)
        axes[0].set_xticks(list(epochs))

        # Loss
        axes[1].plot(epochs, history['loss'], 'b-o', label='Train Loss', linewidth=2, markersize=5)
        axes[1].plot(epochs, history['val_loss'], 'r-s', label='Val Loss', linewidth=2, markersize=5)
        axes[1].set_title(f'{arch_name} — Loss vs Epoch', fontsize=15, fontweight='bold')
        axes[1].set_xlabel('Epoch', fontsize=12)
        axes[1].set_ylabel('Loss', fontsize=12)
        axes[1].legend(fontsize=11)
        axes[1].grid(True, alpha=0.3)
        axes[1].set_xticks(list(epochs))

        plt.tight_layout()
        path = os.path.join(GRAPHS_DIR, f"training_history_{arch_name}_{timestamp}.png")
        fig.savefig(path, dpi=150, bbox_inches='tight')
        plt.close(fig)
        return path

    @staticmethod
    def plot_combined_accuracy(all_histories, timestamp):
        """Both models' accuracy on one graph."""
        fig, ax = plt.subplots(figsize=(12, 6))
        colors = {'MobileNetV2': ('#2196F3', '#90CAF9'), 'EfficientNetB0': ('#4CAF50', '#A5D6A7')}
        
        for arch, history in all_histories.items():
            c = colors.get(arch, ('#FF9800', '#FFE0B2'))
            epochs = range(1, len(history['accuracy']) + 1)
            ax.plot(epochs, history['accuracy'], '-o', color=c[0], label=f'{arch} Train', linewidth=2)
            ax.plot(epochs, history['val_accuracy'], '--s', color=c[1], label=f'{arch} Val', linewidth=2)

        ax.set_title('Accuracy vs Epoch — Both Models', fontsize=16, fontweight='bold')
        ax.set_xlabel('Epoch', fontsize=13)
        ax.set_ylabel('Accuracy', fontsize=13)
        ax.legend(fontsize=11)
        ax.grid(True, alpha=0.3)
        plt.tight_layout()
        path = os.path.join(GRAPHS_DIR, f"combined_accuracy_{timestamp}.png")
        fig.savefig(path, dpi=150, bbox_inches='tight')
        plt.close(fig)
        return path

    @staticmethod
    def plot_combined_loss(all_histories, timestamp):
        """Both models' loss on one graph."""
        fig, ax = plt.subplots(figsize=(12, 6))
        colors = {'MobileNetV2': ('#2196F3', '#90CAF9'), 'EfficientNetB0': ('#4CAF50', '#A5D6A7')}
        
        for arch, history in all_histories.items():
            c = colors.get(arch, ('#FF9800', '#FFE0B2'))
            epochs = range(1, len(history['accuracy']) + 1)
            ax.plot(epochs, history['loss'], '-o', color=c[0], label=f'{arch} Train', linewidth=2)
            ax.plot(epochs, history['val_loss'], '--s', color=c[1], label=f'{arch} Val', linewidth=2)

        ax.set_title('Loss vs Epoch — Both Models', fontsize=16, fontweight='bold')
        ax.set_xlabel('Epoch', fontsize=13)
        ax.set_ylabel('Loss', fontsize=13)
        ax.legend(fontsize=11)
        ax.grid(True, alpha=0.3)
        plt.tight_layout()
        path = os.path.join(GRAPHS_DIR, f"combined_loss_{timestamp}.png")
        fig.savefig(path, dpi=150, bbox_inches='tight')
        plt.close(fig)
        return path

    @staticmethod
    def plot_model_comparison(metrics_dict, timestamp):
        """Bar chart comparing both models across all metrics."""
        models = list(metrics_dict.keys())
        metric_names = ['accuracy', 'precision', 'recall', 'f1_score']
        display_names = ['Accuracy', 'Precision', 'Recall', 'F1-Score']

        x = np.arange(len(display_names))
        width = 0.35
        colors = ['#2196F3', '#4CAF50']

        fig, ax = plt.subplots(figsize=(14, 7))
        for i, model_name in enumerate(models):
            vals = [metrics_dict[model_name].get(m, 0) for m in metric_names]
            bars = ax.bar(x + i * width, vals, width, label=model_name, color=colors[i], alpha=0.85,
                         edgecolor='white', linewidth=1.5)
            for bar, val in zip(bars, vals):
                ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.008,
                        f'{val:.3f}', ha='center', va='bottom', fontsize=11, fontweight='bold')

        ax.set_xlabel('Metric', fontsize=14)
        ax.set_ylabel('Score', fontsize=14)
        ax.set_title('Model Comparison: MobileNetV2 vs EfficientNetB0', fontsize=17, fontweight='bold')
        ax.set_xticks(x + width / 2)
        ax.set_xticklabels(display_names, fontsize=13)
        ax.legend(fontsize=13)
        ax.set_ylim(0, 1.15)
        ax.grid(axis='y', alpha=0.3)
        plt.tight_layout()

        path = os.path.join(GRAPHS_DIR, f"model_comparison_{timestamp}.png")
        fig.savefig(path, dpi=150, bbox_inches='tight')
        plt.close(fig)
        return path


# ======================== MAIN PIPELINE ========================
def main():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    logger = setup_logging(timestamp)

    logger.info("=" * 60)
    logger.info("  MEDICINAL PLANT LEAF DETECTION - TRAINING PIPELINE")
    logger.info(f"  Models: MobileNetV2 vs EfficientNetB0")
    logger.info(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info("=" * 60)

    # System check
    try:
        batch_size = check_system(logger)
    except ImportError:
        logger.info("psutil not available, using default batch size")
        batch_size = BATCH_SIZE

    # PHASE 1: Data Pipeline
    dp = DataPipeline(DATASET_PATH, IMG_SIZE, batch_size, TRAIN_SPLIT, SEED, logger)
    dp.build()
    dp.save_class_indices(timestamp)

    all_metrics = {}
    all_histories = {}
    all_times = {}
    architectures = ['MobileNetV2', 'EfficientNetB0']

    # PHASE 2-3: Train models ONE AT A TIME
    for arch in architectures:
        logger.info(f"\n{'#' * 60}")
        logger.info(f"# PHASE: Building & Training {arch}")
        logger.info(f"{'#' * 60}\n")

        # Check if this model was already trained (resume support)
        import glob
        existing_finals = glob.glob(os.path.join(MODELS_DIR, f"final_{arch}_*.keras"))
        if existing_finals:
            latest = max(existing_finals, key=os.path.getmtime)
            logger.info(f"SKIP: {arch} already trained: {os.path.basename(latest)}")
            logger.info(f"Loading existing model for evaluation...")
            
            loaded_model = keras.models.load_model(latest)
            
            # Load saved history
            hist_json = os.path.join(PROJECT_DIR, f"training_history_{arch.lower()}.json")
            if os.path.exists(hist_json):
                with open(hist_json, 'r') as f:
                    history = json.load(f)
            else:
                history = {'accuracy': [], 'val_accuracy': [], 'loss': [], 'val_loss': []}
            
            all_histories[arch] = history
            all_times[arch] = 0.0
            
            evaluator = Evaluator(dp, logger, timestamp)
            metrics = evaluator.evaluate(loaded_model, arch)
            all_metrics[arch] = metrics
            
            if history.get('accuracy'):
                hist_path = Evaluator.plot_training_history(history, arch, timestamp)
                logger.info(f"Training history plot saved: {hist_path}")
            
            logger.info(f"\n{'='*60}")
            logger.info(f"  COMPLETED (loaded): {arch} — Accuracy: {metrics['accuracy']:.4f} | F1: {metrics['f1_score']:.4f}")
            logger.info(f"{'='*60}\n")
            continue

        # Build model
        model, base_model = ModelFactory.build(arch, dp.num_classes, IMG_SIZE)
        
        param_count = model.count_params()
        logger.info(f"  Total parameters: {param_count:,}")

        # Train (SAFE: one at a time, per-epoch saves)
        trainer = Trainer(model, base_model, arch, dp, timestamp, logger)
        history, train_time = trainer.train()
        trainer.save_final_model()
        
        all_histories[arch] = history
        all_times[arch] = train_time

        # PHASE 4: Evaluate
        evaluator = Evaluator(dp, logger, timestamp)
        metrics = evaluator.evaluate(trainer.model, arch)
        all_metrics[arch] = metrics

        # Plot individual training history
        hist_path = Evaluator.plot_training_history(history, arch, timestamp)
        logger.info(f"Training history plot saved: {hist_path}")

        # PHASE 7: Save training history JSON
        hist_json_path = os.path.join(PROJECT_DIR, f"training_history_{arch.lower()}.json")
        history_serializable = {k: [float(v) for v in vals] for k, vals in history.items()}
        with open(hist_json_path, 'w') as f:
            json.dump(history_serializable, f, indent=2)
        logger.info(f"Training history saved: {hist_json_path}")

        logger.info(f"\n{'='*60}")
        logger.info(f"  COMPLETED: {arch} — Accuracy: {metrics['accuracy']:.4f} | F1: {metrics['f1_score']:.4f}")
        logger.info(f"{'='*60}\n")

        # Clear GPU memory between models
        keras.backend.clear_session()
        tf.compat.v1.reset_default_graph()
        import gc
        gc.collect()
        logger.info("GPU memory cleared. Ready for next model.\n")

    # ============ PHASE 5: Generate ALL comparison graphs ============
    logger.info("\n" + "=" * 60)
    logger.info("  PHASE 5: GENERATING VISUAL ANALYSIS")
    logger.info("=" * 60)

    # Combined accuracy graph
    acc_path = Evaluator.plot_combined_accuracy(all_histories, timestamp)
    logger.info(f"Combined accuracy graph: {acc_path}")

    # Combined loss graph
    loss_path = Evaluator.plot_combined_loss(all_histories, timestamp)
    logger.info(f"Combined loss graph: {loss_path}")

    # Bar chart comparison
    comp_path = Evaluator.plot_model_comparison(all_metrics, timestamp)
    logger.info(f"Model comparison chart: {comp_path}")

    # ============ PHASE 6: Model Comparison Report ============
    logger.info("\n" + "=" * 60)
    logger.info("  PHASE 6: FINAL MODEL COMPARISON REPORT")
    logger.info("=" * 60)

    header = f"{'Model':<16} | {'Accuracy':>10} | {'Precision':>10} | {'Recall':>10} | {'F1-Score':>10} | {'Val Loss':>10} | {'Time (s)':>10}"
    logger.info(header)
    logger.info("-" * len(header))
    for arch in architectures:
        m = all_metrics[arch]
        t = all_times[arch]
        logger.info(
            f"{arch:<16} | {m['accuracy']:>10.4f} | {m['precision']:>10.4f} | "
            f"{m['recall']:>10.4f} | {m['f1_score']:>10.4f} | {m['val_loss']:>10.4f} | {t:>10.1f}"
        )

    # Determine winner by F1 score
    best = max(all_metrics, key=lambda k: all_metrics[k]['f1_score'])
    logger.info(f"\n★ BEST MODEL: {best} (F1-Score: {all_metrics[best]['f1_score']:.4f})")

    # Training stability analysis
    stability_report = []
    for arch in architectures:
        h = all_histories[arch]
        val_accs = h.get('val_accuracy', [])
        if len(val_accs) > 1:
            stability = np.std(val_accs[-5:]) if len(val_accs) >= 5 else np.std(val_accs)
            convergence = next((i for i, a in enumerate(val_accs) if a > 0.7), len(val_accs))
        else:
            stability = 0.0
            convergence = 0
        stability_report.append({
            'model': arch,
            'stability_std': float(stability),
            'convergence_epoch': convergence + 1,
            'peak_val_acc': float(max(val_accs)) if val_accs else 0.0
        })

    logger.info("\nStability Analysis:")
    for s in stability_report:
        logger.info(f"  {s['model']}: Stability(σ)={s['stability_std']:.4f} | "
                     f"Convergence={s['convergence_epoch']} epochs | "
                     f"Peak Val Acc={s['peak_val_acc']:.4f}")

    # Save comparison_report.txt
    report_path = os.path.join(PROJECT_DIR, "comparison_report.txt")
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("=" * 70 + "\n")
        f.write("  MEDICINAL PLANT DETECTION - MODEL COMPARISON REPORT\n")
        f.write(f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 70 + "\n\n")
        f.write(f"Dataset: {DATASET_PATH}\n")
        f.write(f"Classes: {dp.num_classes}\n")
        f.write(f"Train samples: {len(dp.train_paths)} | Val samples: {len(dp.val_paths)}\n")
        f.write(f"Image Size: {IMG_SIZE}x{IMG_SIZE} | Batch Size: {batch_size}\n")
        f.write(f"Epochs: {EPOCHS} (feature extraction) + 5 (fine-tuning)\n\n")
        f.write("-" * 70 + "\n")
        f.write(f"{'Model':<16} | {'Accuracy':>10} | {'Precision':>10} | {'Recall':>10} | {'F1-Score':>10} | {'Time':>10}\n")
        f.write("-" * 70 + "\n")
        for arch in architectures:
            m = all_metrics[arch]
            t = all_times[arch]
            f.write(f"{arch:<16} | {m['accuracy']:>10.4f} | {m['precision']:>10.4f} | "
                    f"{m['recall']:>10.4f} | {m['f1_score']:>10.4f} | {t:>8.1f}s\n")
        f.write("-" * 70 + "\n\n")
        f.write(f"★ BEST MODEL: {best}\n")
        f.write(f"  F1-Score: {all_metrics[best]['f1_score']:.4f}\n")
        f.write(f"  Accuracy: {all_metrics[best]['accuracy']:.4f}\n\n")
        f.write("STABILITY ANALYSIS:\n")
        for s in stability_report:
            f.write(f"  {s['model']}:\n")
            f.write(f"    Stability (σ): {s['stability_std']:.4f}\n")
            f.write(f"    Convergence: Epoch {s['convergence_epoch']}\n")
            f.write(f"    Peak Val Accuracy: {s['peak_val_acc']:.4f}\n\n")
    logger.info(f"Comparison report saved: {report_path}")

    # Save best_model
    best_src = None
    for pat in [f"best_{best}_finetuned_{timestamp}.keras", f"final_{best}_{timestamp}.keras"]:
        p = os.path.join(MODELS_DIR, pat)
        if os.path.exists(p):
            best_src = p
            break
    
    if best_src:
        best_model = keras.models.load_model(best_src)
        
        # Save as .keras (native format — always works)
        best_keras = os.path.join(PROJECT_DIR, "best_model.keras")
        best_model.save(best_keras)
        logger.info(f"Best model saved as: {best_keras}")
        
        # Try saving as .h5 (may fail for models with custom layers)
        try:
            best_h5 = os.path.join(PROJECT_DIR, "best_model.h5")
            best_model.save(best_h5)
            logger.info(f"Best model saved as: {best_h5}")
        except Exception as e:
            logger.warning(f"Could not save .h5 format (using .keras instead): {e}")
            # Copy .keras as fallback
            import shutil
            shutil.copy2(best_keras, os.path.join(PROJECT_DIR, "best_model.h5"))
            logger.info("Copied .keras as best_model.h5 fallback")

    # Save full results JSON
    results = {
        'timestamp': timestamp,
        'dataset': {
            'path': DATASET_PATH,
            'num_classes': dp.num_classes,
            'class_names': dp.class_names,
            'train_size': len(dp.train_paths),
            'val_size': len(dp.val_paths)
        },
        'config': {
            'img_size': IMG_SIZE,
            'batch_size': batch_size,
            'epochs': EPOCHS,
            'optimizer': OPTIMIZER,
            'loss': LOSS,
            'initial_lr': INITIAL_LR,
            'finetune_lr': FINETUNE_LR
        },
        'metrics': all_metrics,
        'training_times': all_times,
        'stability': stability_report,
        'best_model': best
    }
    results_path = os.path.join(MODELS_DIR, f"results_{timestamp}.json")
    with open(results_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    logger.info(f"Results saved: {results_path}")

    # Update project status
    status_path = os.path.join(PROJECT_DIR, "project_status.json")
    with open(status_path, 'w', encoding='utf-8') as f:
        json.dump({
            "project": "Medicinal Plant Leaf Detection + Ayurvedic Recommendation System",
            "status": "TRAINING_COMPLETE",
            "best_model": best,
            "best_f1": all_metrics[best]['f1_score'],
            "best_accuracy": all_metrics[best]['accuracy'],
            "phases": {
                "phase_1_model_selection": "COMPLETE — MobileNetV2 + EfficientNetB0",
                "phase_2_training_setup": "COMPLETE",
                "phase_3_model_training": "COMPLETE",
                "phase_4_metrics_collection": "COMPLETE",
                "phase_5_graph_generation": "COMPLETE",
                "phase_6_model_comparison": "COMPLETE",
                "phase_7_data_saved": "COMPLETE",
                "phase_8_flask_backend": "READY",
                "phase_9_auto_open": "PENDING",
                "phase_10_final_test": "PENDING"
            },
            "outputs": {
                "training_history_mobilenetv2": "training_history_mobilenetv2.json",
                "training_history_efficientnetb0": "training_history_efficientnetb0.json",
                "comparison_report": "comparison_report.txt",
                "best_model": "best_model.h5",
                "graphs": "outputs/graphs/",
                "confusion_matrices": "outputs/",
                "logs": "logs/"
            }
        }, f, indent=2)

    logger.info("\n" + "=" * 60)
    logger.info(f"  ALL TRAINING COMPLETE — {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info("=" * 60)

    # ============ PHASE 8-9: Launch Flask + Auto-open browser ============
    logger.info("\nLaunching Flask app...")
    logger.info("Opening http://127.0.0.1:5000/ in browser...\n")

    app_path = os.path.join(PROJECT_DIR, "app.py")
    if os.path.exists(app_path):
        # Auto-open browser after short delay
        import threading
        def open_browser():
            time.sleep(3)
            webbrowser.open("http://127.0.0.1:5000/")
        threading.Thread(target=open_browser, daemon=True).start()
        
        # Launch Flask
        subprocess.run([sys.executable, app_path], cwd=PROJECT_DIR)
    else:
        logger.error(f"app.py not found at {app_path}")

    return results


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nTraining interrupted by user. Progress has been saved.")
        print("Run again to resume from last checkpoint.")
    except Exception as e:
        print(f"\nFATAL ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)