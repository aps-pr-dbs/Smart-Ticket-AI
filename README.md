# 🎯 AI Complaint Triage System

**Project: AI-Powered Customer Service Triage for E-commerce & Banking**

An intelligent web application that automatically reads Thai customer complaints, categorizes them, assigns priority levels, and routes them to the appropriate departments using OpenTyphoon AI.

---

## 📋 Table of Contents

- [Features](#features)
- [Technology Stack](#technology-stack)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [System Architecture](#system-architecture)
- [Priority Classification](#priority-classification)
- [Testing Examples](#testing-examples)
- [Project Structure](#project-structure)
- [Troubleshooting](#troubleshooting)

---

## ✨ Features

- **🤖 AI-Powered Analysis**: Uses OpenTyphoon's typhoon-v2.1-12b-instruct model for intelligent complaint understanding
- **🇹🇭 Thai Language Support**: Fully optimized for Thai customer complaints
- **🏷️ Automatic Categorization**: Classifies complaints into E-commerce or Banking categories
- **⚡ Priority Assignment**: Assigns Critical, High, Medium, or Low priority levels
- **🎯 Smart Routing**: Recommends appropriate department for each complaint
- **📊 Visual Dashboard**: Clean, intuitive Streamlit interface with color-coded priorities
- **🔄 Few-Shot Learning**: Uses in-context examples for consistent classification

---

## 🛠️ Technology Stack

- **Frontend**: Streamlit 1.31.0
- **AI Model**: OpenTyphoon (typhoon-v2.1-12b-instruct)
- **API Integration**: OpenAI SDK 1.12.0
- **Language**: Python 3.8+
- **Deployment**: Ready for Streamlit Cloud, Heroku, or local hosting

---

## 📦 Installation

### 1. Clone or Download the Project

```bash
# If you have the project in a git repository
git clone <your-repo-url>
cd ai-complaint-triage

# Or simply create a new directory and add the files
mkdir ai-complaint-triage
cd ai-complaint-triage
```

### 2. Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ⚙️ Configuration

### Option 1: Using Streamlit Secrets (Recommended for Production)

1. Create a `.streamlit` directory in your project root:
```bash
mkdir .streamlit
```

2. Create `secrets.toml` file:
```bash
# Create the file
touch .streamlit/secrets.toml
```

3. Add your API key:
```toml
OPENTYPHOON_API_KEY = "your-actual-api-key-here"
```

### Option 2: Using Environment Variables (Good for Development)

```bash
# On Windows
set OPENTYPHOON_API_KEY=your-actual-api-key-here

# On macOS/Linux
export OPENTYPHOON_API_KEY=your-actual-api-key-here
```

### Getting Your OpenTyphoon API Key

1. Visit [OpenTyphoon](https://opentyphoon.ai/)
2. Sign up or log in
3. Navigate to API Keys section
4. Generate a new API key
5. Copy and paste into your configuration

---

## 🚀 Usage

### Running the Application

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

### Using the Interface

1. **Paste Complaint**: Copy a Thai customer complaint into the text area
2. **Click Analyze**: Press the "🔍 Analyze Complaint" button
3. **View Results**: See the categorization, priority, and routing recommendation

---

## 🏗️ System Architecture

### Workflow

```
User Input (Thai Complaint)
        ↓
    Streamlit UI
        ↓
OpenTyphoon API Request
        ↓
AI Analysis (Few-Shot Prompted)
        ↓
    JSON Response
        ↓
Structured Dashboard Display
```

### AI Prompt Engineering

The system uses a carefully crafted system prompt with:

- **English Instructions**: For optimal model comprehension
- **Few-Shot Examples**: 3 examples demonstrating expected behavior
- **Structured Output**: Forces JSON-only responses
- **Priority Guidelines**: Clear rules for severity assessment

---

## ⚡ Priority Classification

| Priority | Criteria | Examples |
|----------|----------|----------|
| 🚨 **Critical** | Financial loss, scams, fraud, security breaches | Account hacking, fraudulent charges, scam orders |
| ⚠️ **High** | Service failures affecting money/access | Failed transfers, payment issues, wrong expensive items |
| ⚡ **Medium** | Delays, minor defects, service quality | Delivery delays, minor product issues |
| ℹ️ **Low** | General inquiries, feedback | Product questions, general feedback |

---

## 🧪 Testing Examples

Use the examples from `test_examples.txt`:

### Critical - E-commerce Scam
```
ผมสั่งซื้อโน้ตบุ๊ค Macbook Pro ราคา 65,000 บาทจากร้านค้าใน Shopee เมื่อสัปดาห์ที่แล้ว ตอนรับพัสดุเปิดกล่องพบว่าเป็นหนังสือเก่าๆ ไม่ใช่โน้ตบุ๊คที่สั่ง ติดต่อร้านค้าไม่ตอบเลย แอดมินแพลตฟอร์มก็ไม่ช่วยเหลือ รู้สึกว่าโดนหลอกเงินจำนวนมาก
```

### High - Banking Transaction Failure
```
โอนเงินผ่านแอป Mobile Banking จำนวน 85,000 บาท แต่เงินหักจากบัญชีของผมแล้ว ไม่เข้าบัญชีผู้รับ ผ่านมา 4 วันแล้ว เงินก้อนโตมากอยู่ในสภาวะลอยลม กังวลมาก
```

### Medium - E-commerce Delivery Delay
```
สั่งเสื้อผ้าจาก Lazada เมื่อวันที่ 15 เมษายน ตอนนี้วันที่ 28 แล้วยังไม่ได้รับสินค้า ตรวจสอบเลขพัสดุพบว่าสินค้าค้างอยู่ที่ Hub มา 5 วันแล้วไม่มีการเคลื่อนไหว
```

---

## 📁 Project Structure

```
ai-complaint-triage/
│
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── test_examples.txt          # Thai complaint examples for testing
├── README.md                  # This file
│
├── .streamlit/
│   └── secrets.toml           # API key configuration (create this)
│
└── venv/                      # Virtual environment (created during setup)
```

---

## 🔧 Troubleshooting

### Issue: "API Key not found"
**Solution**: Make sure you've created `.streamlit/secrets.toml` with your API key or set the environment variable.

### Issue: "JSON Decode Error"
**Solution**: The AI sometimes adds markdown formatting. The code handles this automatically, but if it persists, check the raw response in the expandable section.

### Issue: Model not responding correctly
**Solution**: 
- Verify your API key is valid
- Check your internet connection
- Ensure you have sufficient API credits
- Try lowering the temperature parameter (currently 0.3)

### Issue: Streamlit not starting
**Solution**:
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt

# Clear Streamlit cache
streamlit cache clear
```

---

## 📊 Expected JSON Output Format

```json
{
  "category": "E-commerce | Banking",
  "sub_category": "Specific issue type",
  "priority": "Critical | High | Medium | Low",
  "summary": "Brief Thai summary of the issue",
  "recommended_action": "Department name"
}
```

---

## 🎓 University Project Notes

### Key Features for Evaluation

1. **AI Integration**: Uses state-of-the-art Thai language model
2. **Prompt Engineering**: Implements few-shot learning techniques
3. **Structured Output**: Forces consistent JSON responses
4. **User Interface**: Professional Streamlit dashboard
5. **Real-World Application**: Solves actual business problem

### Possible Improvements for Future Work

- [ ] Add complaint history database
- [ ] Implement user authentication
- [ ] Create analytics dashboard
- [ ] Add email notification system
- [ ] Multi-language support (English + Thai)
- [ ] Integration with ticketing systems

---

## 📝 License

This is a university project. Feel free to use it for educational purposes.

---

## 👨‍💻 Author

**University Final Project**  
AI Complaint Triage for E-commerce & Banking  
Powered by OpenTyphoon AI

---

## 🙏 Acknowledgments

- OpenTyphoon AI for providing the Thai language model
- Streamlit for the amazing web framework
- OpenAI for the SDK compatibility

---

**Built with ❤️ for better customer service experiences**
