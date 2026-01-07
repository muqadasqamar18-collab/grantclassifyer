# Quick Start Guide
# Grant Document Classifier

## 🚀 Get Started in 3 Steps

### Step 1: Install
Choose your platform:

**Mac/Linux:**
```bash
chmod +x install.sh
./install.sh
```

**Windows:**
```
Double-click install.bat
```

**Manual Installation:**
```bash
pip install streamlit pypdf pdfplumber python-docx anthropic
```

---

### Step 2: Run
Launch the application:

**Mac/Linux:**
```bash
./run.sh
```

**Windows:**
```
Double-click run.bat
```

**Manual Launch:**
```bash
streamlit run grant_classifier_app.py
```

---

### Step 3: Use
1. **Upload** your grant documents (PDF, DOCX, or TXT)
2. **Click** "Classify Documents" button
3. **Review** results with 10-point reasoning for each document
4. **Export** results as JSON (optional)

---

## 💡 Tips

### Best Practices
- Upload complete grant applications/solicitations
- Documents should be text-based (not scanned images)
- Multiple files can be processed simultaneously
- Review all 10 indicators for comprehensive understanding

### What Makes a Document "RESPOND"?
- Multi-stage application process
- Extensive writing requirements (>4,000 words)
- Multiple attachments required (7+)
- External validation needed
- Quarterly reporting

### What Makes a Document "FLEX"?
- Simple, single-stage submission
- Short application (<8 pages)
- Few attachments (<3)
- Community-based review
- Trust-oriented approach

---

## 🎯 Example Use Cases

### Grantmakers
- Classify your own grant programs
- Understand funder posture
- Compare application burden across programs

### Grant Seekers
- Assess application complexity before applying
- Understand what documentation is needed
- Prioritize grant opportunities based on capacity

### Researchers
- Study grant accessibility trends
- Analyze application design patterns
- Compare funding approaches

---

## ⚠️ Important Notes

### What IS Considered (Content Requirements)
✓ Writing requirements and word counts
✓ Number of attachments requiring new content
✓ Complexity of questions and instructions
✓ Evaluation and review processes
✓ Reporting and compliance requirements

### What IS NOT Considered (Administrative)
✗ Standard financial documents (P&L, Balance Sheet)
✗ Signatures and authorizations
✗ Submission method (email vs portal)
✗ Pre-existing organizational documents

---

## 📞 Need Help?

### Common Issues

**"Failed to extract text"**
- Ensure PDF is text-based (not scanned image)
- Try converting to DOCX or TXT format

**"Classification error"**
- Check internet connection (API access needed)
- Verify file is not corrupted
- Try processing files individually

**"Installation failed"**
- Ensure Python 3.8+ is installed
- Try installing packages individually
- Check pip is up to date: `pip install --upgrade pip`

---

## 📚 Learn More

- Read full README.md for detailed documentation
- Review classification criteria in the app
- Check exported JSON for complete analysis

---

**Ready to start?** Run the application and upload your first grant document!
