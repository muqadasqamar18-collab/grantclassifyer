# Simple Installation Guide for Non-Developers
# Grant Document Classifier

## ⚠️ IMPORTANT: Read This First

**This application needs:**
1. Python installed on your computer
2. Internet connection (to communicate with Claude AI)
3. An Anthropic API key (get from: https://console.anthropic.com)

---

## 📥 STEP 1: Download All Files

1. Download ALL the files to a folder on your computer (e.g., Desktop/GrantClassifier)
2. Make sure you have these files in the same folder:
   - grant_classifier_app.py
   - requirements.txt
   - install.sh (Mac) or install.bat (Windows)
   - run.sh (Mac) or run.bat (Windows)

---

## 🖥️ STEP 2: Install Python (If You Don't Have It)

### For Windows:
1. Go to: https://www.python.org/downloads/
2. Click the big yellow "Download Python" button
3. Run the installer
4. ⚠️ **IMPORTANT**: Check the box that says "Add Python to PATH"
5. Click "Install Now"
6. Wait for it to finish, then click "Close"

### For Mac:
1. Go to: https://www.python.org/downloads/
2. Download the macOS installer
3. Open the downloaded file and follow the prompts
4. Click "Continue" → "Agree" → "Install"

**How to check if Python is installed:**
- **Windows**: Open Command Prompt (search "cmd" in Start menu), type: `python --version`
- **Mac**: Open Terminal (search "Terminal" in Spotlight), type: `python3 --version`
- You should see something like "Python 3.11.5"

---

## 🔑 STEP 3: Get Your API Key

1. Go to: https://console.anthropic.com
2. Sign up or log in
3. Click "API Keys" in the menu
4. Click "Create Key"
5. Copy the key (it looks like: sk-ant-api03-xxxx...)
6. **SAVE THIS KEY SOMEWHERE SAFE** - you'll need it!

---

## 💻 STEP 4: Set Up Your API Key

### For Windows:
1. Right-click "This PC" or "My Computer"
2. Click "Properties"
3. Click "Advanced system settings"
4. Click "Environment Variables"
5. Under "User variables", click "New"
6. Variable name: `ANTHROPIC_API_KEY`
7. Variable value: (paste your API key)
8. Click OK, OK, OK

### For Mac:
1. Open Terminal
2. Type: `nano ~/.zshrc` (press Enter)
3. Add this line at the bottom (replace with your actual key):
   ```
   export ANTHROPIC_API_KEY="sk-ant-api03-your-key-here"
   ```
4. Press Ctrl+X, then Y, then Enter to save
5. Type: `source ~/.zshrc` (press Enter)

---

## 🚀 STEP 5: Install the Application

### For Windows:
1. Open the folder where you saved all the files
2. Double-click `install.bat`
3. A black window will appear and install everything
4. Wait until you see "Installation successful!"
5. Press any key to close the window

**If that doesn't work:**
1. Open Command Prompt (search "cmd" in Start menu)
2. Type: `cd ` (with a space after cd)
3. Drag the folder where your files are into the Command Prompt window
4. Press Enter
5. Type: `pip install -r requirements.txt`
6. Press Enter and wait

### For Mac:
1. Open Terminal
2. Type: `cd ` (with a space after cd)
3. Drag the folder where your files are into the Terminal window
4. Press Enter
5. Type: `chmod +x install.sh`
6. Press Enter
7. Type: `./install.sh`
8. Press Enter and wait

**If that doesn't work:**
1. In Terminal, navigate to your folder (same as above)
2. Type: `pip3 install -r requirements.txt`
3. Press Enter and wait

---

## ▶️ STEP 6: Run the Application

### For Windows:
1. Double-click `run.bat`
2. A black window will appear
3. After a few seconds, your web browser will open automatically
4. You'll see the Grant Document Classifier app!

**If that doesn't work:**
1. Open Command Prompt
2. Navigate to your folder (cd command like before)
3. Type: `streamlit run grant_classifier_app.py`
4. Press Enter
5. A web address will appear (like http://localhost:8501)
6. Copy that address and paste it in your web browser

### For Mac:
1. Open Terminal
2. Navigate to your folder (cd command like before)
3. Type: `./run.sh`
4. Press Enter
5. Your browser will open automatically

**If that doesn't work:**
1. In Terminal, navigate to your folder
2. Type: `streamlit run grant_classifier_app.py`
3. Press Enter
4. Copy the web address that appears and paste in your browser

---

## 🎯 STEP 7: Use the Application

Once the app opens in your browser:

1. **Upload Documents**:
   - Click "Browse files" button
   - Select your grant document(s) - PDF, Word, or Text files
   - You can select multiple files at once

2. **Classify**:
   - Click the big "🚀 Classify Documents" button
   - Wait while it processes (you'll see a progress bar)

3. **View Results**:
   - Each document shows:
     * Classification (RESPOND or FLEX)
     * Confidence level
     * Explanation
     * 10 specific reasons

4. **Download Results** (optional):
   - Click "Download Results as JSON" to save

---

## 🛑 To Stop the Application

### Windows:
- Go to the black Command Prompt window
- Press Ctrl+C
- Type "Y" if asked
- Close the window

### Mac:
- Go to the Terminal window
- Press Ctrl+C
- Close the window

---

## ❓ Troubleshooting

### "Python is not recognized" (Windows)
- You need to install Python (see Step 2)
- Make sure you checked "Add Python to PATH" during installation
- You may need to restart your computer

### "Command not found" (Mac)
- Use `python3` instead of `python`
- Use `pip3` instead of `pip`

### "API key not found" error
- Make sure you set up your API key correctly (Step 4)
- On Windows, you may need to restart Command Prompt
- On Mac, make sure you ran `source ~/.zshrc`

### Application won't open in browser
- Manually open your browser
- Go to: http://localhost:8501
- If that doesn't work, look for a different address in the black window/Terminal

### "Module not found" error
- Run the install step again
- Make sure you have internet connection

### Files won't upload
- Make sure files are PDF, Word (.docx), or Text (.txt) format
- Check that files aren't password-protected
- Try uploading one file at a time

---

## 💡 Tips

- Keep the black window (Command Prompt/Terminal) open while using the app
- Don't close it until you're done
- You can process multiple documents at once
- Results are not saved automatically - use the download button if you want to keep them

---

## 📞 Still Need Help?

Common issues:
1. **Python not installed** → Follow Step 2 carefully
2. **API key problems** → Double-check you copied the full key
3. **Internet connection** → Application needs internet to work
4. **Files in wrong location** → All files must be in the same folder

---

**That's it! You're ready to classify grant documents!** 🎉
