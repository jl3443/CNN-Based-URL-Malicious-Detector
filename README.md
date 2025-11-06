# 🔒 URL Classifier - Malicious URL Detection System

A deep learning-based URL classification system that detects malicious URLs using the URLNet architecture. This project provides both a modern web interface and command-line interface for real-time URL security analysis.

![Python](https://img.shields.io/badge/Python-3.7-blue.svg)
![TensorFlow](https://img.shields.io/badge/TensorFlow-1.15-orange.svg)
![Flask](https://img.shields.io/badge/Flask-2.2-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

- 🤖 **AI-Powered Detection**: Uses URLNet deep learning model for URL classification
- 🌐 **Modern Web Interface**: Beautiful, responsive web UI for easy URL analysis
- 💻 **Command-Line Interface**: Batch processing and interactive mode
- 📊 **High Accuracy**: Achieves up to **95.94% accuracy** on validation sets
- ⚡ **Real-time Analysis**: Fast URL classification with confidence scores
- 📱 **QR Code Generation**: Generate QR codes for analyzed URLs

## 📋 Requirements

- **Python 3.7** (required for TensorFlow 1.15 compatibility)
- **TensorFlow 1.15.0**
- **Flask 2.2.3**
- See `requirements.txt` for complete dependency list

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd url_classifier_latest-2
```

### 2. Set Up Environment

**Using Conda (Recommended):**

```bash
# Create Python 3.7 environment
conda create -n py37 python=3.7
conda activate py37

# Install dependencies
pip install -r requirements.txt
```

**Using pip (if Python 3.7 is already installed):**

```bash
pip install -r requirements.txt
```

### 3. Verify Installation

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

## 📁 Project Structure

```
url_classifier_latest-2/
├── web_interface.py          # Flask web application (main entry point)
├── interface.py              # Command-line interface
├── test_url_classifier.py    # Environment testing script
├── utils.py                  # Utility functions for URL processing
├── requirements.txt          # Python dependencies
├── README.md                 # This file
│
├── checkpoints/              # Trained model checkpoints
│   ├── model-81000.*         # ⭐ Recommended checkpoint (95.94% accuracy)
│   ├── model-100000.*        # Alternative checkpoint
│   └── model-812500.*        # Alternative checkpoint
│
├── dictionaries/             # Character dictionaries
│   └── full_dataset_bs256chars_dict.p
│
└── templates/                # Web interface templates
    └── index.html            # Modern web UI
```

## 🖥️ Usage

### Web Interface (Recommended) 🌐

Start the web server:

```bash
python web_interface.py
```

Then open your browser and navigate to:
- **Local**: http://localhost:5000
- **Network**: http://your-ip-address:5000

**Features:**
- ✨ Modern, responsive UI
- ⚡ Real-time URL classification
- 📊 Confidence scores and probability breakdowns
- 🎨 Beautiful gradient design

### Command-Line Interface 💻

#### Interactive Mode

```bash
python interface.py
```

Enter URLs one by one for classification. Type `quit` to exit.

#### Batch Mode

```bash
python interface.py --batch https://example.com https://google.com
```

#### Test Mode

```bash
python interface.py --test
```

Runs a predefined set of test URLs.

#### Generate QR Codes

```python
# In interface.py, set generate_qr=True
python interface.py --batch https://example.com
```

## 🔧 Configuration

Edit `web_interface.py` or `interface.py` to modify settings:

```python
# Model checkpoint (choose from available checkpoints)
checkpoint_path = "./checkpoints/model-81000"  # Recommended

# Character dictionary path
char_dict_path = "./dictionaries/full_dataset_bs256chars_dict.p"

# Maximum character length for URL processing
max_len_chars = 200
```

### Available Checkpoints

| Checkpoint | Validation Accuracy | Notes |
|------------|---------------------|-------|
| **model-81000** | **95.94%** | ⭐ Recommended - Best performance |
| model-100000 | ~95.6% | Alternative option |
| model-812500 | ~95.6% | Alternative option |

## 📊 Model Performance

Based on training logs (`best_checkpoints_summary.csv`):

| Dataset | Best Step | Accuracy |
|---------|-----------|----------|
| full_dataset_bs256val_logs | 81000 | **95.94%** |
| full_datasetval_logs | 85000 | 95.60% |
| malicious_bs128_v3val_logs | 2450 | 94.56% |

**Recommended**: Use `model-81000` for best performance.

## 🧪 Testing

Run the comprehensive test suite:

```bash
python test_url_classifier.py
```

This verifies:
- ✅ All required Python packages are installed
- ✅ Model files can be loaded
- ✅ Dictionary files are accessible
- ✅ Environment is properly configured

## 🌐 Making the Web Interface Public

### Option 1: Local Network Access

The web interface is already configured to accept connections from your local network:

```bash
python web_interface.py
```

Access from other devices on the same network using your computer's IP address:
- Find your IP: `ipconfig` (Windows) or `ifconfig` (Linux/Mac)
- Access: `http://your-ip-address:5000`

### Option 2: Using ngrok (Temporary Public Access)

1. Install ngrok: https://ngrok.com/download
2. Install pyngrok: `pip install pyngrok`
3. Run ngrok: `ngrok http 5000`
4. Share the public URL provided by ngrok

### Option 3: Production Deployment

For production use, consider:
- **WSGI Server**: Use Gunicorn or uWSGI instead of Flask's development server
- **Reverse Proxy**: Set up Nginx as a reverse proxy
- **HTTPS**: Configure SSL certificates for secure connections
- **Cloud Platforms**: Deploy on AWS, GCP, Azure, or Heroku
- **Docker**: Containerize the application for easy deployment

**Example with Gunicorn:**
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 web_interface:app
```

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

**Example with curl:**
```bash
curl -X POST http://localhost:5000/classify \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com"}'
```

## 🔍 How It Works

1. **URL Preprocessing**: Input URL is processed and converted to character sequences
2. **Feature Extraction**: Character-level features are extracted using the trained dictionary
3. **Model Inference**: URLNet model classifies the URL as BENIGN or MALICIOUS
4. **Confidence Calculation**: Softmax probabilities are calculated for both classes
5. **Result Display**: Results are shown with confidence scores and probability breakdowns

### Architecture

- **URLNet**: Deep learning architecture for URL classification
- **Character-level Embedding**: Uses character sequences for feature extraction
- **CNN-based**: Convolutional neural networks for pattern recognition

## 🛠️ Development

### Project Components

- **`utils.py`**: Core utility functions for URL processing and model operations
  - URL parsing and tokenization
  - Character sequence conversion
  - Model input preparation

- **`web_interface.py`**: Flask application with REST API
  - Model loading and management
  - URL classification endpoint
  - Web server configuration

- **`interface.py`**: Command-line interface
  - Interactive and batch modes
  - QR code generation
  - Result formatting

- **`templates/index.html`**: Modern web UI
  - Responsive design
  - Real-time updates
  - Beautiful gradient styling

### Key Functions

- `load_model()`: Loads the trained TensorFlow model
- `predict_url()`: Classifies a single URL
- `char_id_x()`: Converts URLs to character ID sequences
- `pad_seq_in_word()`: Pads sequences to fixed length

## 🐛 Troubleshooting

### Common Issues

**1. TensorFlow import errors:**
```bash
# Ensure Python 3.7 is used
python --version  # Should show 3.7.x
```

**2. Model loading fails:**
- Check that checkpoint files exist in `./checkpoints/`
- Verify checkpoint path in configuration

**3. Dictionary loading fails:**
- Check that dictionary file exists in `./dictionaries/`
- Verify dictionary path in configuration

**4. Port already in use:**
```bash
# Change port in web_interface.py
app.run(host='0.0.0.0', port=8080)  # Use different port
```

## 📄 License

[Add your license here]

## 👤 Author

**Kyle Lu**

## 🙏 Acknowledgments

- URLNet architecture for URL classification
- TensorFlow team for the deep learning framework
- Flask team for the web framework
- All contributors and testers

## 📞 Support & Contributing

- **Issues**: Open an issue on GitHub for bugs or feature requests
- **Contributions**: Pull requests are welcome!
- **Questions**: Check existing issues or create a new one

## 📚 Additional Resources

- [TensorFlow 1.15 Documentation](https://www.tensorflow.org/versions/r1.15/api_docs)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [URLNet Paper](https://arxiv.org/abs/1802.03162)

---

**⚠️ Important Notes:**

- This project uses **TensorFlow 1.15.0**, which requires **Python 3.7**
- The model checkpoints are large files (~8.8MB each)
- Ensure sufficient disk space for model files and dictionaries
- For production use, consider using a production WSGI server instead of Flask's development server

**🎉 Happy URL Classifying!**
