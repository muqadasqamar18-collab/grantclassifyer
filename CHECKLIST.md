# ✅ Quick Setup Checklist

Print this page and check off each step as you complete it!

---

## Before You Start
- [ ] Downloaded all files to one folder on your computer
- [ ] Have internet connection
- [ ] Know where your files are saved

---

## Setup Steps

### 1️⃣ Install Python
- [ ] **Windows**: Downloaded from python.org
- [ ] **Windows**: Checked "Add Python to PATH" box during install
- [ ] **Mac**: Downloaded and installed from python.org
- [ ] Verified Python works: Opened Command Prompt/Terminal and typed `python --version` or `python3 --version`

### 2️⃣ Get API Key
- [ ] Went to https://console.anthropic.com
- [ ] Created an account or logged in
- [ ] Created an API key
- [ ] Saved the API key somewhere safe (it starts with "sk-ant-api03-")

### 3️⃣ Set Up API Key
- [ ] **Windows**: Added ANTHROPIC_API_KEY to Environment Variables
- [ ] **Mac**: Added key to .zshrc file
- [ ] **Both**: Restarted Command Prompt/Terminal after adding key

### 4️⃣ Install Application
- [ ] **Windows**: Ran install.bat (double-clicked) OR ran `pip install -r requirements.txt`
- [ ] **Mac**: Ran `./install.sh` OR ran `pip3 install -r requirements.txt`
- [ ] Saw "Installation successful!" message
- [ ] No error messages appeared

### 5️⃣ Test Run
- [ ] **Windows**: Double-clicked run.bat OR typed `streamlit run grant_classifier_app.py`
- [ ] **Mac**: Ran `./run.sh` OR typed `streamlit run grant_classifier_app.py`
- [ ] Browser opened automatically showing the app
- [ ] Can see "Grant Document Classifier" title

---

## Using the App

- [ ] Clicked "Browse files" and selected a document
- [ ] Clicked "Classify Documents" button
- [ ] Saw progress bar and results appear
- [ ] Results show classification and 10 reasoning points

---

## When Done

- [ ] Pressed Ctrl+C in the Command Prompt/Terminal window
- [ ] Closed the browser tab
- [ ] Closed Command Prompt/Terminal

---

## ⚠️ If Something Goes Wrong

**Can't find Python?**
→ Install Python from python.org and check "Add to PATH"

**API Key error?**
→ Double-check you set the environment variable correctly

**Install fails?**
→ Make sure you have internet connection and try again

**App won't open?**
→ Manually go to http://localhost:8501 in your browser

**Files won't classify?**
→ Make sure they're PDF, DOCX, or TXT format

---

## 📞 Quick Commands Reference

### Windows (Command Prompt)
```
cd [drag folder here]
pip install -r requirements.txt
streamlit run grant_classifier_app.py
```

### Mac (Terminal)
```
cd [drag folder here]
pip3 install -r requirements.txt
streamlit run grant_classifier_app.py
```

---

**✨ All checked? You're ready to use the Grant Classifier!**

Keep this checklist handy for next time you run the application.
