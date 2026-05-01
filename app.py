"""
==========================================================================
  AI-Based Medicinal Plant Leaf Detection - Flask Backend
  Serves the trained model for inference and medical recommendations
  Models: MobileNetV2 + EfficientNetB0
==========================================================================
"""
import os
import json
import glob
import pickle
import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras.preprocessing import image as keras_image
from flask import Flask, render_template, request, jsonify, url_for
from werkzeug.utils import secure_filename
import warnings
warnings.filterwarnings('ignore')
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

# ======================== CONFIG ========================
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
MODELS_DIR  = os.path.join(PROJECT_DIR, "models")
UPLOAD_DIR  = os.path.join(PROJECT_DIR, "static", "uploads")
PLANTS_JSON = os.path.join(PROJECT_DIR, "plants_data.json")

IMG_SIZE = 224
ALLOWED_EXT = {'png', 'jpg', 'jpeg'}

os.makedirs(UPLOAD_DIR, exist_ok=True)

# ======================== FLASK APP ========================
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_DIR
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16 MB

# ======================== LOAD PLANTS DB ========================
plants_db = {}
if os.path.exists(PLANTS_JSON):
    with open(PLANTS_JSON, 'r', encoding='utf-8') as f:
        plants_db = json.load(f)
    print(f"[OK] Loaded plants database: {len(plants_db)} plants")
else:
    print(f"[WARN] plants_data.json not found at {PLANTS_JSON}")

# ======================== LOAD MODEL ========================
model = None
class_indices = {}
idx_to_class = {}

def load_best_model():
    """Find and load the best available model from models/ or project root."""
    global model, class_indices, idx_to_class

    # Check for best_model in project root first
    best_h5 = os.path.join(PROJECT_DIR, 'best_model.h5')
    best_keras = os.path.join(PROJECT_DIR, 'best_model.keras')
    
    model_path = None
    
    if os.path.exists(best_keras):
        model_path = best_keras
    elif os.path.exists(best_h5):
        model_path = best_h5
    elif os.path.isdir(MODELS_DIR):
        # Search in models/ directory
        patterns = ['best_*finetuned*.keras', 'final_*.keras', 'best_*.keras', '*.h5']
        for pat in patterns:
            matches = glob.glob(os.path.join(MODELS_DIR, pat))
            if matches:
                model_path = max(matches, key=os.path.getmtime)
                break
        
        if not model_path:
            all_models = glob.glob(os.path.join(MODELS_DIR, '*.keras')) + \
                         glob.glob(os.path.join(MODELS_DIR, '*.h5'))
            if all_models:
                model_path = max(all_models, key=os.path.getmtime)

    if model_path:
        try:
            model = keras.models.load_model(model_path)
            print(f"[OK] Model loaded: {os.path.basename(model_path)}")
        except Exception as e:
            print(f"[ERR] Failed to load model {model_path}: {e}")
            return
    else:
        print("[WARN] No model found. Run train.py first.")
        return

    # Load class indices
    pkl_files = glob.glob(os.path.join(MODELS_DIR, 'class_indices_*.pkl'))
    if pkl_files:
        pkl_path = max(pkl_files, key=os.path.getmtime)
        with open(pkl_path, 'rb') as f:
            class_indices = pickle.load(f)
        idx_to_class = {v: k for k, v in class_indices.items()}
        print(f"[OK] Class indices loaded: {len(class_indices)} classes")
    else:
        class_names = sorted(plants_db.keys())
        class_indices = {n: i for i, n in enumerate(class_names)}
        idx_to_class = {i: n for i, n in enumerate(class_names)}
        print(f"[WARN] Using fallback class names from plants_data.json")

load_best_model()

# ======================== HELPERS ========================
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXT

def predict_image(filepath):
    """Run inference on an image; return (class_name, confidence, top3)."""
    if model is None:
        return None, 0.0, []

    img = keras_image.load_img(filepath, target_size=(IMG_SIZE, IMG_SIZE))
    arr = keras_image.img_to_array(img)
    arr = np.expand_dims(arr, axis=0) / 255.0

    preds = model.predict(arr, verbose=0)[0]
    top_idx = int(np.argmax(preds))
    confidence = float(preds[top_idx])
    predicted_class = idx_to_class.get(top_idx, "Unknown")

    top3_idx = np.argsort(preds)[-3:][::-1]
    top3 = [
        {'class': idx_to_class.get(int(i), str(i)),
         'confidence': float(preds[i])}
        for i in top3_idx
    ]
    return predicted_class, confidence, top3

def get_plant_info(name):
    """Look up plant info with flexible matching."""
    if not name:
        return None
    if name in plants_db:
        return plants_db[name]
    key_lower = name.lower().replace(' ', '_')
    for db_key, data in plants_db.items():
        if db_key.lower() == key_lower:
            return data
    for db_key, data in plants_db.items():
        if key_lower in db_key.lower() or db_key.lower() in key_lower:
            return data
    return None

# ======================== ROUTES ========================
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400

    file = request.files['file']
    if file.filename == '' or not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file. Use PNG/JPG/JPEG.'}), 400

    if model is None:
        return jsonify({'error': 'No trained model available. Please run train.py first.'}), 503

    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)

    predicted_class, confidence, top3 = predict_image(filepath)

    if predicted_class is None:
        return jsonify({'error': 'Prediction failed'}), 500

    plant_info = get_plant_info(predicted_class) or {
        'common_name': predicted_class.replace('_', ' ').title(),
        'scientific_name': 'Pending',
        'hindi_name': '', 'family': 'Unknown',
        'description': 'Details are being added to our database.',
        'medicinal_uses': [], 'health_benefits': [],
        'how_to_use': [], 'precautions': [],
        'ayurvedic_properties': {}
    }

    return jsonify({
        'success': True,
        'predicted_class': predicted_class,
        'confidence': confidence,
        'top_3_predictions': top3,
        'image_url': url_for('static', filename=f'uploads/{filename}'),
        'plant_info': plant_info
    })

@app.route('/api/plants')
def api_plants():
    plants = []
    for key, info in plants_db.items():
        plants.append({
            'name': key,
            'common_name': info.get('common_name', key),
            'scientific_name': info.get('scientific_name', ''),
            'hindi_name': info.get('hindi_name', ''),
            'family': info.get('family', ''),
            'description': (info.get('description', '')[:120] + '...')
        })
    return jsonify(plants)

@app.route('/api/plant/<name>')
def api_plant_detail(name):
    info = get_plant_info(name)
    if info:
        return jsonify(info)
    return jsonify({'error': 'Plant not found'}), 404

@app.route('/health')
def health():
    return jsonify({
        'status': 'ok',
        'model_loaded': model is not None,
        'classes': len(class_indices),
        'plants_in_db': len(plants_db)
    })

# ======================== MAIN ========================
if __name__ == '__main__':
    print("\n" + "=" * 50)
    print("  Medicinal Plant Detection System")
    print("  MobileNetV2 + EfficientNetB0")
    print("=" * 50)
    print(f"  Model: {'Loaded' if model else 'NOT LOADED (run train.py)'}")
    print(f"  Classes: {len(class_indices)}")
    print(f"  Plants DB: {len(plants_db)}")
    print(f"  URL: http://127.0.0.1:5000")
    print("=" * 50 + "\n")
    app.run(debug=False, host='0.0.0.0', port=5000)