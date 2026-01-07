# Grant Document Classifier - Project Structure

## 📁 Files Included

```
grant-document-classifier/
│
├── grant_classifier_app.py    # Main Streamlit application
├── requirements.txt            # Python dependencies
├── README.md                   # Comprehensive documentation
├── QUICKSTART.md              # Quick start guide
│
├── install.sh                 # Installation script (Mac/Linux)
├── run.sh                     # Launcher script (Mac/Linux)
├── install.bat                # Installation script (Windows)
├── run.bat                    # Launcher script (Windows)
│
└── PROJECT_STRUCTURE.md       # This file
```

## 📋 File Descriptions

### Core Application
- **grant_classifier_app.py** (Main application file)
  - Streamlit web interface
  - Document text extraction (PDF, DOCX, TXT)
  - Claude AI classification logic
  - Results display and export functionality
  - ~600 lines of Python code

### Dependencies
- **requirements.txt** (Package requirements)
  - streamlit: Web application framework
  - pypdf: PDF text extraction
  - pdfplumber: Advanced PDF processing
  - python-docx: Word document processing
  - anthropic: Claude AI API client

### Documentation
- **README.md** (Full documentation)
  - Detailed feature descriptions
  - Installation instructions
  - Usage guide
  - Technical specifications
  - Troubleshooting section
  - ~400 lines

- **QUICKSTART.md** (Quick reference)
  - 3-step getting started guide
  - Common use cases
  - Important notes
  - Quick troubleshooting
  - ~150 lines

### Installation & Launcher Scripts

#### Unix/Linux/Mac
- **install.sh** (Installation script)
  - Checks Python version
  - Installs all dependencies
  - Provides next steps
  - Executable: `chmod +x install.sh && ./install.sh`

- **run.sh** (Launcher script)
  - Starts the Streamlit server
  - Opens browser automatically
  - Executable: `chmod +x run.sh && ./run.sh`

#### Windows
- **install.bat** (Installation script)
  - Checks Python installation
  - Installs dependencies
  - Provides instructions
  - Usage: Double-click or run from cmd

- **run.bat** (Launcher script)
  - Launches the application
  - Opens in default browser
  - Usage: Double-click or run from cmd

## 🔧 Technical Details

### Application Architecture
```
User Interface (Streamlit)
         ↓
File Upload Handler
         ↓
Text Extraction Layer
    ├── PDF (pypdf/pdfplumber)
    ├── DOCX (python-docx)
    └── TXT (native Python)
         ↓
Claude AI Classification
         ↓
Results Processing
         ↓
Display & Export
```

### Key Functions

**Document Processing:**
- `extract_text()` - Main extraction router
- `extract_text_from_pdf()` - PDF text extraction
- `extract_text_from_docx()` - Word document extraction
- `extract_text_from_txt()` - Text file reading

**Classification:**
- `classify_document_with_claude()` - AI classification
- `display_classification_result()` - Results rendering

**UI Components:**
- `main()` - Application entry point
- File uploader interface
- Progress tracking
- Results dashboard
- Export functionality

### Data Flow
1. User uploads documents → Temporary storage
2. Text extraction → In-memory processing
3. Claude API call → Classification analysis
4. Results rendering → Web display
5. Optional export → JSON file download

## 🚀 Getting Started

### Quick Installation (Recommended)
**Mac/Linux:**
```bash
./install.sh
./run.sh
```

**Windows:**
```
1. Double-click install.bat
2. Double-click run.bat
```

### Manual Installation
```bash
pip install -r requirements.txt
streamlit run grant_classifier_app.py
```

## 📊 Classification System

### Analysis Framework
The application evaluates documents across **13 dimensions**:
1. Application Structure & Gating
2. External Evidence Requirements
3. Writing Effort & Volume
4. Question Specificity
5. Demonstrable Outcomes & Metrics
6. Reviewer Expertise
7. Post-Award Monitoring
8. Organizational Capacity Assessment
9. Evidence Framework
10. Budget Justification
11. Sustainability & Exit Strategy
12. Submission Infrastructure
13. Program Design & Evaluation

### Output Format
Each classification includes:
- **Category**: RESPOND or FLEX
- **Confidence**: HIGH, MEDIUM, or LOW
- **Justification**: 2-3 sentence explanation
- **Indicators**: 10 specific evidence points
- **Export**: JSON with full analysis

## 💻 System Requirements

### Minimum Requirements
- Python 3.8 or higher
- 4GB RAM
- Internet connection (for Claude API)
- Modern web browser

### Recommended
- Python 3.10 or higher
- 8GB RAM
- Stable internet connection

### Supported Operating Systems
- macOS 10.14+
- Windows 10+
- Linux (Ubuntu 20.04+, Debian 10+, etc.)

## 📦 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| streamlit | ≥1.28.0 | Web application framework |
| pypdf | ≥3.17.0 | PDF text extraction |
| pdfplumber | ≥0.10.0 | Advanced PDF processing |
| python-docx | ≥1.1.0 | Word document processing |
| anthropic | ≥0.18.0 | Claude AI API client |

## 🔐 Security & Privacy

### Data Handling
- Documents processed in memory only
- No permanent storage of uploaded files
- Text sent to Claude API for classification
- No document content in exported results
- API calls encrypted (HTTPS)

### API Usage
- Requires Anthropic API access
- Handled automatically in Claude.ai environment
- For local use: Set `ANTHROPIC_API_KEY` environment variable

## 📈 Future Enhancements (Potential)

- [ ] OCR support for scanned PDFs
- [ ] Batch export to CSV/Excel
- [ ] Custom classification criteria
- [ ] Historical analysis tracking
- [ ] Multi-language support
- [ ] Comparison mode for documents
- [ ] Integration with grant databases

## 📝 Version History

### Version 1.0.0 (Current)
- Initial release
- PDF, DOCX, TXT support
- Claude AI classification
- 10-point reasoning
- JSON export
- Cross-platform support

## 🤝 Contributing

To modify or extend:
1. Edit `grant_classifier_app.py` for functionality changes
2. Update `CLASSIFICATION_CRITERIA` for classification logic
3. Modify CSS in app for styling changes
4. Extend `extract_text()` for new file formats

## 📞 Support

For issues or questions:
1. Check QUICKSTART.md for common issues
2. Review README.md for detailed documentation
3. Examine error messages in application
4. Verify Python and package versions

---

**Version**: 1.0.0  
**Last Updated**: January 2025  
**License**: Proprietary  
**Built with**: Python, Streamlit, Claude AI
