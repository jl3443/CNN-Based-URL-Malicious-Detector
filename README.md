# URL Classifier - Malicious URL Detection System

A deep learning-based URL classification system that detects malicious URLs using URLNet architecture. This project provides both a web interface and command-line interface for real-time URL security analysis.

## 🎯 Features

- **AI-Powered Detection**: Uses URLNet deep learning model for URL classification
- **Web Interface**: Beautiful, modern web UI for easy URL analysis
- **Command-Line Interface**: Batch processing and interactive mode
- **High Accuracy**: Achieves up to 95.94% accuracy on validation sets
- **Real-time Analysis**: Fast URL classification with confidence scores

## 📋 Requirements

- Python 3.7+
- TensorFlow 1.15.0
- Flask 2.2.3
- See `requirements.txt` for complete dependency list

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd url_classifier_latest-2
```

### 2. Install Dependencies

```bash
# Using pip
pip install -r requirements.txt

# Or using conda (recommended for TensorFlow 1.15)
conda create -n py37 python=3.7
conda activate py37
pip install -r requirements.txt
```

### 3. Verify Installation

```bash
python test_url_classifier.py
```

This will test:
- ✅ All required imports
- ✅ Model loading capability
- ✅ Dictionary loading

## 📁 Project Structure

```
url_classifier_latest-2/
├── web_interface.py          # Flask web application
├── interface.py              # Command-line interface
├── test_url_classifier.py    # Environment testing script
├── utils.py                  # Utility functions for URL processing
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── checkpoints/              # Trained model checkpoints
│   ├── model-81000.*         # Recommended checkpoint
│   ├── model-100000.*        # Alternative checkpoint
│   └── model-812500.*        # Alternative checkpoint
├── dictionaries/             # Character dictionaries
│   └── full_dataset_bs256chars_dict.p
└── templates/                # Web interface templates
    └── index.html            # Web UI
```

## 🖥️ Usage

### Web Interface (Recommended)

Start the web server:

```bash
python web_interface.py
```

Then open your browser and navigate to:
- **Local**: http://localhost:5000
- **Network**: http://your-ip-address:5000

The web interface provides:
- Modern, responsive UI
- Real-time URL classification
- Confidence scores and probability breakdowns
- Detailed analysis results

### Command-Line Interface

#### Interactive Mode

```bash
python interface.py
```

Enter URLs one by one for classification.

#### Batch Mode

```bash
python interface.py --batch https://example.com https://google.com
```

#### Test Mode

```bash
python interface.py --test
```

Runs a predefined set of test URLs.

## 🔧 Configuration

Edit `web_interface.py` or `interface.py` to modify:

```python
# Model checkpoint (choose from available checkpoints)
checkpoint_path = "./checkpoints/model-81000"

# Character dictionary path
char_dict_path = "./dictionaries/full_dataset_bs256chars_dict.p"

# Maximum character length
max_len_chars = 200
```

## 📊 Model Performance

Based on training logs:

| Checkpoint | Validation Accuracy | Dataset |
|------------|-------------------|---------|
| model-81000 | 95.94% | full_dataset_bs256val_logs |
| model-85000 | 95.60% | full_datasetval_logs |
| model-2450 | 94.56% | malicious_bs128_v3val_logs |

**Recommended**: Use `model-81000` for best performance.

## 🧪 Testing

Run the test suite to verify your environment:

```bash
python test_url_classifier.py
```

Expected output:
```
=== URL Classifier Environment Test ===

1. Testing imports...
✅ TensorFlow version: 1.15.0
✅ NumPy version: 1.21.6
✅ All imports successful!

2. Testing dictionary loading...
✅ Character dictionary loaded, size: XXX

3. Testing model loading...
✅ Model files found
✅ Model loaded successfully

🎉 All tests passed! Your URL classifier environment is ready.
```

## 🌐 Making the Web Interface Public

### Option 1: Local Network Access

The web interface is already configured to accept connections from your local network. Just run:

```bash
python web_interface.py
```

Then access it from other devices on the same network using your computer's IP address.

### Option 2: Using ngrok (Temporary Public Access)

1. Install ngrok: https://ngrok.com/download
2. Install pyngrok: `pip install pyngrok`
3. Run the deployment script (if available)

### Option 3: Production Deployment

For production use, consider:
- Using a production WSGI server (e.g., Gunicorn, uWSGI)
- Setting up proper firewall rules
- Using HTTPS with SSL certificates
- Deploying on cloud platforms (AWS, GCP, Azure)

## 📝 API Usage

The web interface provides a REST API endpoint:

### POST /classify

**Request:**
```json
{
  "url": "https://example.com"
}
```

**Response:**
```json
{
  "result": "BENIGN",
  "confidence": 0.9876,
  "benign_prob": 0.9876,
  "malicious_prob": 0.0124,
  "url": "https://example.com"
}
```

## 🔍 How It Works

1. **URL Preprocessing**: The input URL is processed and converted to character sequences
2. **Feature Extraction**: Character-level features are extracted using the trained dictionary
3. **Model Inference**: The URLNet model classifies the URL as BENIGN or MALICIOUS
4. **Confidence Calculation**: Softmax probabilities are calculated for both classes
5. **Result Display**: Results are shown with confidence scores and probability breakdowns

## 🛠️ Development

### Project Components

- **URLNet Architecture**: Deep learning model for URL classification
- **Character-level Embedding**: Uses character sequences for feature extraction
- **Flask Backend**: RESTful API for URL classification
- **Modern Frontend**: Responsive web interface with real-time updates

### Key Files

- `utils.py`: Core utility functions for URL processing and model operations
- `web_interface.py`: Flask application with REST API
- `interface.py`: Command-line interface with batch processing support
- `templates/index.html`: Modern web UI

## 📄 License

[Add your license here]

## 👤 Author

Kyle Lu

## 🙏 Acknowledgments

- URLNet architecture for URL classification
- TensorFlow team for the deep learning framework
- Flask team for the web framework

## 📞 Support

For issues, questions, or contributions, please open an issue on GitHub.

---

**Note**: This project uses TensorFlow 1.15.0, which requires Python 3.7. Make sure your environment is properly configured before installation.

