# 🔧 Troubleshooting Guide
## Common Problems and Solutions

---

## Problem: "Python is not recognized" or "Command not found"

**This means:** Python is not installed or not set up correctly

**Solution:**
1. Install Python from https://www.python.org/downloads/
2. **IMPORTANT for Windows**: During installation, CHECK the box "Add Python to PATH"
3. Restart your computer
4. Try again

**To verify it worked:**
- Open Command Prompt (Windows) or Terminal (Mac)
- Type: `python --version` (Windows) or `python3 --version` (Mac)
- You should see: "Python 3.x.x"

---

## Problem: "API key not found" or API errors

**This means:** The application can't find your Anthropic API key

**Solution for Windows:**
1. Press Windows key, search "environment variables"
2. Click "Edit the system environment variables"
3. Click "Environment Variables" button
4. Check if you see "ANTHROPIC_API_KEY" in the list
5. If not there, click "New" and add it:
   - Variable name: `ANTHROPIC_API_KEY`
   - Variable value: Your full API key (starts with sk-ant-api03-)
6. Click OK on all windows
7. Close Command Prompt and open a new one
8. Try running the app again

**Solution for Mac:**
1. Open Terminal
2. Type: `echo $ANTHROPIC_API_KEY` and press Enter
3. If nothing appears, your key isn't set
4. Type: `nano ~/.zshrc`
5. Add this line (replace with your real key):
   ```
   export ANTHROPIC_API_KEY="sk-ant-api03-your-actual-key-here"
   ```
6. Press Ctrl+X, then Y, then Enter
7. Type: `source ~/.zshrc`
8. Try running the app again

**To get a new API key:**
- Go to https://console.anthropic.com
- Click "API Keys"
- Click "Create Key"
- Copy the entire key

---

## Problem: Installation fails or "No module named..."

**This means:** The required programs didn't install properly

**Solution:**
1. Make sure you have internet connection
2. Try installing packages one at a time:

**Windows:**
```
pip install streamlit
pip install pypdf
pip install pdfplumber
pip install python-docx
pip install anthropic
```

**Mac:**
```
pip3 install streamlit
pip3 install pypdf
pip3 install pdfplumber
pip3 install python-docx
pip3 install anthropic
```

3. If you see permission errors, try adding `--user` at the end:
   - Example: `pip install streamlit --user`

---

## Problem: Browser doesn't open automatically

**This means:** The app started but the browser didn't launch

**Solution:**
1. Look at the black window (Command Prompt/Terminal)
2. You should see text like: "Local URL: http://localhost:8501"
3. Copy that address
4. Open your web browser manually
5. Paste the address in the address bar
6. Press Enter

**Default address to try:** http://localhost:8501

---

## Problem: "Address already in use" or Port error

**This means:** The app is already running, or another program is using port 8501

**Solution:**
1. Close any other Command Prompt/Terminal windows
2. Try running the app again
3. If still not working, you can specify a different port:
   - `streamlit run grant_classifier_app.py --server.port 8502`
   - Then go to: http://localhost:8502

---

## Problem: Files won't upload or extract

**This means:** The file format isn't supported or file is corrupted

**Supported formats:**
- ✅ PDF files (.pdf) - must be text-based, not scanned images
- ✅ Word documents (.docx)
- ✅ Plain text files (.txt)

**Try this:**
1. Make sure file extension is correct (.pdf, .docx, .txt)
2. Try opening the file in its normal program first (Adobe Reader, Word, etc.)
3. If it's a scanned PDF, you'll need to convert it to text first
4. Try uploading just one file to test

---

## Problem: Classification takes forever or fails

**This means:** Network issues or API problems

**Check:**
1. Do you have internet connection? Test by opening a website
2. Is your API key correct? Check in Anthropic console
3. Is the document very large? Try a smaller document first
4. Try uploading files one at a time instead of in batch

---

## Problem: Results don't make sense

**This means:** The document might not be a grant application

**Remember:**
- This tool is designed for grant applications and solicitations
- It won't work well on random documents
- Best results with complete grant applications

---

## Problem: Can't find the files I downloaded

**Solution:**
1. Check your Downloads folder
2. Search your computer for "grant_classifier_app.py"
3. Make sure ALL files are in the SAME folder:
   - grant_classifier_app.py
   - requirements.txt
   - install.bat or install.sh
   - run.bat or run.sh

---

## Problem: Everything installed but won't run

**Try this complete restart:**

**Windows:**
1. Close all Command Prompt windows
2. Open a NEW Command Prompt
3. Type: `cd ` and then drag your folder into the window
4. Press Enter
5. Type: `streamlit run grant_classifier_app.py`
6. Press Enter

**Mac:**
1. Close all Terminal windows
2. Open a NEW Terminal
3. Type: `cd ` and then drag your folder into the window
4. Press Enter
5. Type: `streamlit run grant_classifier_app.py`
6. Press Enter

---

## Still Stuck?

### Before asking for help, gather this info:
1. What operating system? (Windows 10, Windows 11, Mac, etc.)
2. What's your Python version? (`python --version`)
3. What exact error message do you see?
4. What step did you get to?

### Helpful commands to check your setup:

**Check Python:**
```
python --version
```

**Check if packages installed:**
```
pip list
```

**Check API key (should show your key):**
- Windows: `echo %ANTHROPIC_API_KEY%`
- Mac: `echo $ANTHROPIC_API_KEY`

---

## Quick Reset

**If nothing works, start fresh:**

1. Uninstall Python
2. Restart computer
3. Reinstall Python (remember to check "Add to PATH")
4. Download all application files again
5. Follow the installation guide from the beginning

---

**Most Common Mistake:** Forgetting to check "Add Python to PATH" during Windows installation. If you forgot, uninstall Python and reinstall it!
