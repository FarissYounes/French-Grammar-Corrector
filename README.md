# 🇫🇷 French Grammar Corrector (Offline)

This project uses a Hugging Face model to automatically correct French text:
- spelling
- accents
- grammar
- conjugation

---

## 📦 Installation

### 1. Create a virtual environment

```bash
python -m venv venv
venv\Scripts\activate
source venv/bin/activate
```
### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Download the model locally
```bash
huggingface-cli download fdemelo/t5-base-spell-correction-fr --local-dir .\models\t5
```

### 4. Launch the program
```bash
python ./fr-grammar-correction.py
```