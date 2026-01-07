# Grant Document Classifier

A powerful Streamlit web application that automatically classifies grant solicitation and application documents into two categories: **RESPOND** (high rigor, formal compliance) or **FLEX** (accessible, trust-based).

## 🎯 Features

- **Multi-format Support**: Processes PDF, DOCX, and TXT files
- **Batch Processing**: Analyze multiple documents simultaneously
- **AI-Powered Classification**: Uses Claude AI (Sonnet 4) for intelligent analysis
- **Detailed Reasoning**: Provides 10 specific indicators for each classification
- **Export Results**: Download classification results as JSON
- **User-Friendly Interface**: Clean, intuitive web interface with progress tracking

## 📋 Classification Criteria

### RESPOND Category
Documents that manage risk through:
- Upfront rigor and formal compliance
- Expert validation and structured processes
- Designed to filter for capacity and precision

**Key Signals:**
- Multi-stage application process
- External validation requirements (IRB, regulatory approvals)
- Writing burden > 4,000 words or > 15 pages
- 7+ original content attachments required
- Quarterly reporting and intensive compliance
- Expert peer review evaluation

### FLEX Category
Documents that manage risk through:
- Accessibility and trust
- Learning-oriented approach
- Designed to reduce barriers and accept local knowledge

**Key Signals:**
- Single-stage submission
- Document < 8 pages with simple prompts
- < 3 content-creation attachments required
- Final report only
- Community review process
- Explicit welcome to new/small organizations

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Quick Start

1. **Clone or download the application files**

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install streamlit pypdf pdfplumber python-docx anthropic
```

3. **Run the application**:
```bash
streamlit run grant_classifier_app.py
```

4. **Access the app**:
The application will automatically open in your browser at `http://localhost:8501`

## 📖 Usage Guide

### Step 1: Upload Documents
- Click "Browse files" or drag-and-drop grant documents
- Supported formats: PDF, DOCX, TXT
- Upload single or multiple files

### Step 2: Classify
- Click the "🚀 Classify Documents" button
- Wait for processing (progress bar shows status)
- Text extraction and AI analysis happen automatically

### Step 3: Review Results
Each document shows:
- **Classification**: RESPOND or FLEX
- **Confidence Level**: HIGH, MEDIUM, or LOW
- **Justification**: 2-3 sentence explanation
- **10 Key Indicators**: Specific evidence from the document

### Step 4: Export (Optional)
- Download results as JSON for record-keeping
- Includes timestamp, summary statistics, and detailed analysis

## 🔍 Analysis Dimensions

The classifier evaluates documents on 13 key dimensions:

1. **Application Structure & Gating**: Multi-stage vs single-stage
2. **External Evidence**: Third-party validation requirements
3. **Writing Effort & Volume**: Page count and word requirements
4. **Question Specificity**: Compound vs simple questions
5. **Outcomes & Metrics**: Quantitative vs qualitative expectations
6. **Reviewer Expertise**: Peer review vs staff review
7. **Post-Award Monitoring**: Quarterly vs annual reporting
8. **Capacity Assessment**: Formal scoring vs self-reported
9. **Evidence Framework**: Logic models vs narrative
10. **Budget Justification**: Line-item vs summary
11. **Sustainability Strategy**: Required vs optional
12. **Submission Infrastructure**: Portal requirements
13. **Program Design**: Formal methodology vs flexible

## ⚙️ Technical Details

### Architecture
- **Frontend**: Streamlit for web interface
- **Document Processing**: pypdf, pdfplumber, python-docx for text extraction
- **AI Classification**: Anthropic Claude API (Sonnet 4)
- **Output**: JSON export with structured results

### Text Extraction
- **PDF**: Uses pdfplumber (primary) with pypdf fallback
- **DOCX**: Extracts text from paragraphs and tables
- **TXT**: Supports UTF-8 and Latin-1 encoding

### API Usage
- Requires Anthropic API access (handled automatically in Claude.ai environment)
- For local use, set `ANTHROPIC_API_KEY` environment variable

## 🎨 Customization

### Modify Classification Criteria
Edit the `CLASSIFICATION_CRITERIA` variable in `grant_classifier_app.py` to adjust:
- Decision thresholds
- Indicator weights
- Hard switch rules

### Styling
Modify the CSS in the `st.markdown()` section to change:
- Color schemes
- Layout spacing
- Component styling

### Add File Types
Extend `extract_text()` function to support additional formats:
```python
elif file_ext == '.rtf':
    return extract_text_from_rtf(file_path)
```

## 📊 Output Format

### JSON Export Structure
```json
{
  "timestamp": "2025-01-06T...",
  "total_documents": 3,
  "summary": {
    "RESPOND": 2,
    "FLEX": 1
  },
  "documents": [
    {
      "name": "grant_application.pdf",
      "result": {
        "classification": "RESPOND",
        "confidence": "HIGH",
        "justification": "...",
        "indicators": ["...", "...", ...]
      }
    }
  ]
}
```

## 🛠️ Troubleshooting

### PDF Extraction Issues
- **Problem**: Text not extracting from scanned PDFs
- **Solution**: PDFs must be text-based, not image-based. Consider OCR pre-processing.

### API Errors
- **Problem**: Classification fails with API error
- **Solution**: Ensure valid API access and sufficient token limits

### Memory Issues
- **Problem**: Large files cause crashes
- **Solution**: Process files individually or reduce batch size

### Installation Errors
- **Problem**: Package installation fails
- **Solution**: Use `--break-system-packages` flag if needed:
```bash
pip install package_name --break-system-packages
```

## 📝 Important Notes

### Neutral Factors
The following do NOT influence classification:
- Standard financial attachments (P&L, Balance Sheet, Audits, Form 990s)
- Signature requirements
- Submission method (email vs portal)

### Content vs Administrative
The classifier focuses on **content requirements**, not administrative friction.

## 🔒 Privacy & Security

- Documents are processed locally during classification
- Text is sent to Claude API for analysis
- No documents are permanently stored
- Export files contain only classification results, not original documents

## 📚 Additional Resources

- [Anthropic Claude API Documentation](https://docs.anthropic.com)
- [Streamlit Documentation](https://docs.streamlit.io)
- Classification criteria based on grant funding research and best practices

## 🤝 Support

For issues or questions:
1. Check the troubleshooting section
2. Review the classification criteria
3. Examine exported JSON for detailed analysis

## 📄 License

This application is provided as-is for grant analysis purposes.

---

**Version**: 1.0.0  
**Last Updated**: January 2025  
**Built with**: Streamlit, Claude AI, Python
