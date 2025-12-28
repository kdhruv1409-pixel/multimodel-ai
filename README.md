# MultiModal AI Suite - Production-Ready Content Generation Platform

A comprehensive AI-powered content generation platform demonstrating advanced software engineering, API integration, and multi-modal AI implementation .

## 🚀 Core Features & AI Integration

- **🤖 AI Text Generator**: Google Gemini 2.5 Flash integration with custom prompt engineering
- **🎨 AI Image Generator**: Stable Diffusion XL via Hugging Face InferenceClient  
- **📱 QR Code Generator**: Dynamic QR creation with PIL image processing & customization
- **🎭 Color Palette Extractor**: ColorThief algorithm with K-means clustering visualization
- **🔊 Audio Generator**: Multi-language TTS with real-time Google Translate integration

## 🛠️ Complete Technical Stack

### **AI & Machine Learning**
```python
# Production AI APIs & Models
- Google Gemini 2.5 Flash         # Latest LLM for fast text generation
- Stable Diffusion XL Base 1.0   # State-of-the-art image synthesis
- Hugging Face InferenceClient   # Model serving infrastructure
- Google Text-to-Speech (gTTS)   # Neural voice synthesis
- Google Translate API           # Real-time translation service
- ColorThief Algorithm           # Computer vision color extraction
```

### **Backend Architecture**
```python
# Core Dependencies (requirements.txt)
streamlit                # Modern web framework
google-generativeai     # Gemini API client
huggingface-hub         # HF model integration  
qrcode[pil]            # QR generation with PIL
colorthief             # Color analysis
gtts                   # Text-to-speech
python-dotenv          # Environment management
matplotlib             # Scientific visualization
Pillow                 # Advanced image processing
requests               # HTTP client with timeout handling
```

### **Software Engineering & Architecture**
```
MultiModal/
├── app.py                    # Main Streamlit application with routing
├── utils.py                  # Shared utilities & API key management
├── requirements.txt          # Production dependencies
├── .env                      # Secure environment variables
├── src/                      # Modular package architecture
│   ├── __init__.py          # Python package initialization
│   ├── text_generator.py    # Gemini API integration
│   ├── image_generator.py   # Stable Diffusion implementation
│   ├── qr_generator.py      # QR code generation with PIL
│   ├── color_extractor.py   # ColorThief & matplotlib integration
│   └── audio_generator.py   # gTTS & translation services
└── venv/                     # Isolated virtual environment
```

### **Advanced Implementation Details**

#### **🤖 Text Generation Engine**
- **API**: Google Generative AI SDK with error handling
- **Model**: Gemini 2.5 Flash with custom temperature & token limits
- **Features**: Content type selection, tone control, length optimization
- **Architecture**: Async processing with real-time feedback

#### **🎨 Image Generation Pipeline**  
- **API**: Hugging Face InferenceClient with stabilityai/stable-diffusion-xl-base-1.0
- **Resolution**: 1024x1024 high-quality output
- **Features**: Style transfer, artistic rendering, prompt enhancement
- **Processing**: PIL image handling with BytesIO streaming

#### **📱 QR Code System**
- **Library**: qrcode[pil] with advanced customization
- **Features**: Error correction levels, custom sizing, PNG export
- **Image Processing**: PIL integration for transparency & styling
- **Output**: High-resolution downloadable files

#### **🎭 Color Analysis Engine**
- **Algorithm**: ColorThief K-means clustering for dominant colors
- **Visualization**: Matplotlib scientific plotting
- **Features**: 1-10 color extraction, hex/RGB format support
- **Processing**: NumPy arrays for palette representation

#### **🔊 Audio Generation & Translation**
- **TTS Engine**: Google Text-to-Speech with 7+ language support
- **Translation**: Real-time Google Translate API integration
- **Languages**: English, Spanish, French, German, Italian, Portuguese, Hindi
- **Output**: MP3 audio streaming with download functionality

## 🚀 Quick Start

### **1. Environment Setup**
```bash
# Clone repository
git clone <your-repo-url>
cd MultiModal

# Create virtual environment  
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux

# Install dependencies
pip install -r requirements.txt
```

### **2. API Configuration**
Create `.env` file:
```env
GOOGLE_API_KEY=your_google_gemini_api_key
HUGGINGFACE_API_KEY=your_huggingface_token
```

### **3. Launch Application**
```bash
streamlit run app.py
```

## 📊 Features Showcase

### **Live Demo Screenshots**
- 🤖 **Text Generation**: Custom prompts with Gemini 2.5 Flash
- 🎨 **AI Art Creation**: High-quality image synthesis 
- 📱 **QR Code Builder**: Dynamic QR generation with customization
- 🎭 **Color Analysis**: Smart palette extraction from images
- 🔊 **Voice Synthesis**: Multi-language audio generation

## 🔧 API Keys Setup Guide

### **Google Gemini API**
1. Visit [Google AI Studio](https://makersuite.google.com/)
2. Create new project & generate API key
3. Add to `.env`: `GOOGLE_API_KEY=your_key_here`

### **Hugging Face Token**
1. Sign up at [Hugging Face](https://huggingface.co/)
2. Go to Settings → Access Tokens
3. Create new token with read access
4. Add to `.env`: `HUGGINGFACE_API_KEY=your_token_here`

## 🚨 Troubleshooting

### **Common Issues & Solutions**
```bash
# Issue: Module not found errors
pip install --upgrade pip
pip install -r requirements.txt

# Issue: API rate limits
# Solution: Wait 1 minute between requests or upgrade API plan

# Issue: Large image generation timeout
# Solution: Use shorter prompts or try multiple times
```

#