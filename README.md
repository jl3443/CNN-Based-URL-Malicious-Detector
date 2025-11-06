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
- 🔍 **Character-level Analysis**: Advanced character sequence processing

## 📋 Requirements

### System Requirements

- **Python 3.7** (required for TensorFlow 1.15 compatibility)
- **Operating System**: Windows, Linux, or macOS
- **RAM**: Minimum 4GB (8GB recommended)
- **Disk Space**: ~2GB for model files and dependencies

### Python Dependencies

- **TensorFlow 1.15.0** - Deep learning framework
- **Flask 2.2.3** - Web framework
- **NumPy 1.21.6** - Numerical computing
- **TFLearn 0.5.0** - High-level TensorFlow API
- **QRCode 7.4.2** - QR code generation

See `requirements.txt` for complete dependency list.

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/scamai/url_classifier_latest.git
cd url_classifier_latest-2
```

### 2. Set Up Environment

**Using Conda (Recommended for TensorFlow 1.15):**

```bash
# Create Python 3.7 environment
conda create -n url_classifier python=3.7
conda activate url_classifier

# Install dependencies
pip install -r requirements.txt
```

**Using Virtual Environment (if Python 3.7 is installed):**

```bash
# Create virtual environment
python3.7 -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/macOS)
source venv/bin/activate

# Install dependencies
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
├── web_interface.py          # Flask web application
├── interface.py              # Command-line interface
├── test_url_classifier.py    # Environment testing script
├── utils.py                  # Utility functions for URL processing
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── checkpoints/              # Trained model checkpoints
│   ├── model-81000.*         # Recommended checkpoint (95.94% accuracy)
│   ├── model-100000.*        # Alternative checkpoint
│   └── model-812500.*        # Alternative checkpoint
├── dictionaries/             # Character dictionaries
│   ├── full_dataset_bs256chars_dict.p
│   ├── full_dataset_bs256subwords_dict.p
│   └── full_dataset_bs256words_dict.p
├── templates/                # Web interface templates
│   └── index.html            # Web UI
└── URLNet_Test_Interface.ipynb  # Jupyter notebook for testing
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

Enter URLs one by one for classification. Type `quit` or `exit` to stop.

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

Based on training logs and validation results:

| Checkpoint | Validation Accuracy | Dataset | Status |
|------------|-------------------|---------|--------|
| model-81000 | **95.94%** | full_dataset_bs256val_logs | ✅ **Recommended** |
| model-100000 | 95.60% | full_datasetval_logs | ✅ Available |
| model-812500 | 94.56% | malicious_bs128_v3val_logs | ✅ Available |

**Recommended**: Use `model-81000` for best performance.

## 🧪 Testing

### Environment Test

Run the test suite to verify your environment:

```bash
python test_url_classifier.py
```

### Jupyter Notebook

For interactive testing and experimentation:

```bash
# Install Jupyter (if not already installed)
pip install jupyter ipykernel

# Launch Jupyter
jupyter notebook URLNet_Test_Interface.ipynb
```

## 🌐 Making the Web Interface Public

### Option 1: Local Network Access

The web interface is already configured to accept connections from your local network:

```bash
python web_interface.py
```

Access it from other devices on the same network using your computer's IP address.

### Option 2: Using ngrok (Temporary Public Access)

1. Install ngrok: https://ngrok.com/download
2. Install pyngrok: `pip install pyngrok`
3. Run ngrok tunnel to port 5000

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

**Example using curl:**
```bash
curl -X POST http://localhost:5000/classify \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com"}'
```

## 🔍 How It Works

1. **URL Preprocessing**: The input URL is processed and converted to character sequences
2. **Feature Extraction**: Character-level features are extracted using the trained dictionary
3. **Model Inference**: The URLNet model classifies the URL as BENIGN or MALICIOUS
4. **Confidence Calculation**: Softmax probabilities are calculated for both classes
5. **Result Display**: Results are shown with confidence scores and probability breakdowns

### Architecture

- **URLNet**: Character-level CNN for URL classification
- **Character Embedding**: Maps characters to dense vectors
- **Convolutional Layers**: Extract features from character sequences
- **Classification Layer**: Binary classification (BENIGN/MALICIOUS)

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
- `templates/index.html`: Modern web UI with gradient design
- `test_url_classifier.py`: Environment verification script

### Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## ⚠️ Troubleshooting

### Common Issues

**1. TensorFlow Import Error**
```
Solution: Ensure Python 3.7 is installed and TensorFlow 1.15 is correctly installed
```

**2. Model Loading Failed**
```
Solution: Check that checkpoint files exist in ./checkpoints/ directory
```

**3. Dictionary Loading Error**
```
Solution: Verify dictionary file exists at ./dictionaries/full_dataset_bs256chars_dict.p
```

**4. Port Already in Use**
```
Solution: Change port in web_interface.py or kill process using port 5000
```

**5. NumPy Compatibility Issues**
```
Solution: Use NumPy 1.21.6 which is compatible with TensorFlow 1.15
```

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

**Kyle Lu**

- GitHub: [@scamai](https://github.com/scamai)
- Repository: [url_classifier_latest](https://github.com/scamai/url_classifier_latest)

## 🙏 Acknowledgments

- URLNet architecture for URL classification
- TensorFlow team for the deep learning framework
- Flask team for the web framework
- All contributors and users of this project

## 📞 Support

For issues, questions, or contributions:
- Open an issue on [GitHub](https://github.com/scamai/url_classifier_latest/issues)
- Check existing issues for solutions
- Review the troubleshooting section above

## 📚 References

- URLNet: Learning a URL Representation with Deep Learning for Malicious URL Detection
- TensorFlow Documentation: https://www.tensorflow.org/versions/r1.15/api_docs
- Flask Documentation: https://flask.palletsprojects.com/

---

**Note**: This project uses TensorFlow 1.15.0, which requires Python 3.7. Make sure your environment is properly configured before installation. For best results, use the recommended `model-81000` checkpoint which achieves 95.94% validation accuracy.
