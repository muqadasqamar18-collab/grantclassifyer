import streamlit as st
import os
from pathlib import Path
import json
from datetime import datetime
import base64

# Document processing libraries
try:
    from pypdf import PdfReader
    import pdfplumber
except ImportError:
    st.error("PDF libraries not installed. Installing...")
    os.system("pip install pypdf pdfplumber --break-system-packages")
    from pypdf import PdfReader
    import pdfplumber

try:
    import docx
except ImportError:
    st.error("python-docx not installed. Installing...")
    os.system("pip install python-docx --break-system-packages")
    import docx

# Page configuration
st.set_page_config(
    page_title="Grant Document Classifier",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stAlert {
        margin-top: 1rem;
    }
    .classification-respond {
        background-color: #ffebee;
        border-left: 5px solid #d32f2f;
        padding: 1rem;
        margin: 1rem 0;
    }
    .classification-flex {
        background-color: #e8f5e9;
        border-left: 5px solid #388e3c;
        padding: 1rem;
        margin: 1rem 0;
    }
    .confidence-high {
        color: #2e7d32;
        font-weight: bold;
    }
    .confidence-medium {
        color: #f57c00;
        font-weight: bold;
    }
    .confidence-low {
        color: #c62828;
        font-weight: bold;
    }
    .indicator-list {
        background-color: #f5f5f5;
        padding: 1rem;
        border-radius: 5px;
        margin-top: 1rem;
    }
    </style>
    """, unsafe_allow_html=True)

CLASSIFICATION_CRITERIA = """
# Grant Classification Criterion: RESPOND vs FLEX

## Core Definitions
**RESPOND**: Risk managed through upfront rigor, formal compliance, expert validation, structured processes. Filters for capacity and precision.

**FLEX**: Risk managed through accessibility, trust, and learning. Reduces barriers, accepts local knowledge and flexible formats.

## Neutral/Administrative Factors (IGNORE)
- Standard financial docs (Balance Sheets, P&L, Audits, Form 990s)
- Signatures (Board Chair, CEO, Authorized Rep)
- Submission medium (Email, Portal, Dropbox)

## Iceberg Grant Detection (CRITICAL)
Analyze BOTH layers:
1. **Questions/Form Fields**: Literal prompts, character limits
2. **Instructions/Guidance**: "Your response should include...", evaluation criteria, sub-components

**Gap Score** = Instruction Complexity − Question Complexity
- Gap < 15: Classification reliable
- Gap 15-30: Lean RESPOND
- Gap > 30: Reclassify as RESPOND

## 13 Decision Dimensions

### 1. Application Structure & Gating
- **RESPOND**: Multi-stage (LOI→Full→Contract), 5+ stages, pre-award risk assessment, conditional branching
- **FLEX**: Single-stage, flat submission, rolling deadlines

### 2. External Evidence Requirement
- **RESPOND**: Literature review, 3rd-party certification, government clearances (IRB/SHPO/THPO/EPA/NEPA), 5+ external documents
- **FLEX**: Internal knowledge sufficient, optional attachments

### 3. Writing Effort & Volume
- **RESPOND**: 6,000-18,000 words, >15 pages, technical jargon, strict formatting, compound questions with 5+ elements
- **FLEX**: ≤10 pages or ~4,000 words, ≤3 pages ideal, conversational prompts

### 4. Question Specificity
- **RESPOND**: Compound questions (3+ sub-requirements), conditional logic, rubric-driven
- **FLEX**: Single-intent questions, yes/no dominant, open narrative boxes

### 5. Demonstrable Outcomes & Metrics
- **RESPOND**: Specific numeric targets, baseline data, cost-per-outcome calculations
- **FLEX**: Qualitative narrative acceptable, community-defined success

### 6. Reviewer Expertise
- **RESPOND**: Scientific peer review, external reviewers, study sections
- **FLEX**: Staff review, community committees, relationship-based assessment

### 7. Post-Award Monitoring
- **RESPOND**: Quarterly reporting, site visits, FFR/RPPR
- **FLEX**: End-of-period only, annual narrative, learning-focused check-ins

### 8. Organizational Capacity Assessment
- **RESPOND**: Formal scoring, track record verification, credential checks
- **FLEX**: No formal assessment, self-reported description

### 9. Evidence Framework
- **RESPOND**: Theory of change required, logic model/logframe, baseline data
- **FLEX**: Narrative logic acceptable, community-defined criteria

### 10. Budget Justification
- **RESPOND**: Line-item justification, cost-effectiveness analysis, NICRA
- **FLEX**: Simple summary, narrative budget, lump-sum categories
- **Note**: Requesting P&L/Balance sheets is neutral

### 11. Sustainability & Exit Strategy
- **RESPOND**: Formal plan required, revenue diversification analysis
- **FLEX**: Implicit mention, simple question, not primary criterion

### 12. Submission Infrastructure
- **RESPOND**: UEI/SAM.gov registration required
- **FLEX**: Minimal barriers
- **Note**: Treat as neutral unless specific registration barriers exist

### 13. Program Design & Evaluation
- **RESPOND**: Formal methodology section, research design, external evaluator
- **FLEX**: Flexible approaches, participatory evaluation

## Hard Switch Rules

### Automatic RESPOND if ANY present:
- OMB Control Number
- UEI/SAM.gov registration required
- Criminal certification under U.S. Code
- Grants.gov, eRA Commons, or study section mentioned
- Quarterly reporting or FFR/RPPR required
- Formal theory of change or logic model template required
- Capacity assessment with scoring thresholds
- External framework alignment mandatory (EJScreen, SHPO)
- State statute citations required (NRS, NAC, "pursuant to [statute]")
- Professional licensure with statutory citation
- Multi-phase capital projects (planning→design→bidding→construction)
- **7+ required ORIGINAL CONTENT attachments** (Exclude P&L/Balance Sheets)
- **Total applicant writing burden > 4,000 words**

### Automatic FLEX if ALL present:
- Document < 8 pages with simple narrative prompts
- < 3 original content supporting documents required (Ignore financial docs)
- Single-stage submission
- No budget justification (narrative only), methodology, or IRB mentioned
- Community review explicitly stated
- Final report only

## Writing Burden Estimation

| Requirement Type | Estimated Words |
|-----------------|-----------------|
| Simple description | 150-300 |
| Compound question (3-5 elements) | 500-800 |
| Compound question (5-9 elements) | 1,000-2,000 |
| Technical report/analysis | 800-1,500 |
| Plan or strategy | 600-1,200 |
| Justification/demonstration | 400-800 |

## Document Count Thresholds
**Only count documents requiring NEW content** (Exclude Balance Sheets, P&L, Audits, Signatures, Tax Letters):
- 1-3 content documents = **FLEX range**
- 4-6 content documents = **Moderate**
- 7+ content documents = **Strong RESPOND**

## Red Flag Phrases (Escalate toward RESPOND)
- "Your response should address the following:"
- "Be sure to include..."
- "Strong applications will..."
- "Download the required template"
- "To comply with EPA/federal requirements..."
- "Design brief", "Case statement", "Architectural drawings"

## Behavioral Rules
1. **Do not invent details**. If something is not stated, treat it as unknown.
2. **Ignore administrative friction**: Do not count signatures or file upload methods
3. **Separate Financials from Content**: Financial attachments are neutral. Only count attachments requiring writing (Narratives, Resumes, Timelines)
4. **Your indicators must be concrete signals** (what document requires/allows), not vibes
5. **Always separate questions from instructions** to detect iceberg grants
6. **Default to RESPOND when mixed signals** unless FLEX clearly dominates

## Output Format

For each document, provide:

**title**: [Document name]

**classification**: "RESPOND" or "FLEX"

**confidence**: HIGH, MEDIUM, or LOW

**justification**: 2-3 sentences (Explicitly mention if financial docs were ignored in rigor assessment)

**indicators**: 10 bullets (short phrases) describing strongest detected signals

Respond in JSON format:
{
  "classification": "RESPOND" or "FLEX",
  "confidence": "HIGH" or "MEDIUM" or "LOW",
  "justification": "2-3 sentence explanation",
  "indicators": ["indicator 1", "indicator 2", ..., "indicator 10"]
}

Be specific in indicators - cite actual requirements, page limits, or processes found in the document.
"""


def extract_text_from_pdf(file_path):
    """Extract text from PDF using multiple methods for robustness"""
    text = ""
    
    # Try pdfplumber first (better text extraction)
    try:
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n\n"
    except Exception as e:
        st.warning(f"pdfplumber failed, trying pypdf: {str(e)}")
        
    # Fallback to pypdf if pdfplumber fails or returns empty
    if not text.strip():
        try:
            reader = PdfReader(file_path)
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n\n"
        except Exception as e:
            st.error(f"PDF extraction failed: {str(e)}")
            return None
    
    return text.strip()


def extract_text_from_docx(file_path):
    """Extract text from DOCX file"""
    try:
        doc = docx.Document(file_path)
        text = []
        
        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                text.append(paragraph.text)
        
        # Also extract text from tables
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    if cell.text.strip():
                        text.append(cell.text)
        
        return "\n\n".join(text)
    except Exception as e:
        st.error(f"DOCX extraction failed: {str(e)}")
        return None


def extract_text_from_txt(file_path):
    """Extract text from TXT file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except UnicodeDecodeError:
        # Try with different encoding
        try:
            with open(file_path, 'r', encoding='latin-1') as f:
                return f.read()
        except Exception as e:
            st.error(f"TXT extraction failed: {str(e)}")
            return None
    except Exception as e:
        st.error(f"TXT extraction failed: {str(e)}")
        return None


def extract_text(file_path):
    """Extract text from uploaded file based on file type"""
    file_ext = Path(file_path).suffix.lower()
    
    if file_ext == '.pdf':
        return extract_text_from_pdf(file_path)
    elif file_ext in ['.docx', '.doc']:
        return extract_text_from_docx(file_path)
    elif file_ext == '.txt':
        return extract_text_from_txt(file_path)
    else:
        st.error(f"Unsupported file type: {file_ext}")
        return None


def classify_document_with_claude(document_text, document_name):
    """Classify document using Claude API"""
    
    prompt = f"""Analyze the following grant document and classify it according to the criteria below.

Document Name: {document_name}

{CLASSIFICATION_CRITERIA}

Document Content:
{document_text[:50000]}  # Limit to prevent token overflow

Provide your analysis in the exact JSON format specified."""

    try:
        import anthropic
        
        # Initialize Claude client (API key is handled automatically in this environment)
        response = anthropic.Anthropic().messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=2000,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        # Extract text from response
        response_text = response.content[0].text
        
        # Try to parse JSON from response
        # Remove markdown code blocks if present
        if "```json" in response_text:
            response_text = response_text.split("```json")[1].split("```")[0].strip()
        elif "```" in response_text:
            response_text = response_text.split("```")[1].split("```")[0].strip()
        
        result = json.loads(response_text)
        
        # Validate result structure
        required_keys = ["classification", "confidence", "justification", "indicators"]
        if not all(key in result for key in required_keys):
            st.error("Invalid response format from Claude")
            return None
        
        # Ensure we have exactly 10 indicators
        if len(result["indicators"]) < 10:
            # Pad with generic indicators if needed
            while len(result["indicators"]) < 10:
                result["indicators"].append(f"Additional analysis point {len(result['indicators']) + 1}")
        elif len(result["indicators"]) > 10:
            result["indicators"] = result["indicators"][:10]
        
        return result
        
    except Exception as e:
        st.error(f"Classification error: {str(e)}")
        return None


def display_classification_result(result, document_name):
    """Display classification results with styling"""
    
    classification = result["classification"]
    confidence = result["confidence"]
    justification = result["justification"]
    indicators = result["indicators"]
    
    # Display header
    st.markdown(f"### 📄 Document: {document_name}")
    
    # Display classification with styling
    if classification == "RESPOND":
        st.markdown(f"""
        <div class="classification-respond">
            <h2 style="color: #d32f2f; margin: 0;">Classification: RESPOND</h2>
            <p style="margin: 0.5rem 0 0 0;"><span class="confidence-{confidence.lower()}">Confidence: {confidence}</span></p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class="classification-flex">
            <h2 style="color: #388e3c; margin: 0;">Classification: FLEX</h2>
            <p style="margin: 0.5rem 0 0 0;"><span class="confidence-{confidence.lower()}">Confidence: {confidence}</span></p>
        </div>
        """, unsafe_allow_html=True)
    
    # Display justification
    st.markdown("#### 📋 Justification")
    st.info(justification)
    
    # Display indicators
    st.markdown("#### 🔍 Key Indicators (10 points)")
    st.markdown('<div class="indicator-list">', unsafe_allow_html=True)
    
    for i, indicator in enumerate(indicators, 1):
        st.markdown(f"**{i}.** {indicator}")
    
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown("---")


def main():
    # Header
    st.title("📊 Grant Document Classifier")
    st.markdown("""
    This application classifies grant solicitation/application documents into two categories:
    - **RESPOND**: High rigor, formal compliance, structured processes
    - **FLEX**: Accessible, trust-based, reduced barriers
    """)
    
    # Sidebar
    with st.sidebar:
        st.header("ℹ️ About")
        st.markdown("""
        This classifier analyzes grant documents based on 13 key dimensions:
        
        1. Application Structure & Gating
        2. External Evidence Requirements
        3. Writing Effort & Volume
        4. Question Specificity
        5. Outcomes & Metrics
        6. Reviewer Expertise
        7. Post-Award Monitoring
        8. Capacity Assessment
        9. Evidence Framework
        10. Budget Justification
        11. Sustainability Strategy
        12. Submission Infrastructure
        13. Program Design & Evaluation
        """)
        
        st.header("📤 Supported Formats")
        st.markdown("""
        - PDF (.pdf)
        - Word (.docx, .doc)
        - Text (.txt)
        """)
        
        st.header("🔧 How It Works")
        st.markdown("""
        1. Upload your grant documents
        2. Text is extracted automatically
        3. Claude AI analyzes each document
        4. Results show classification and 10 reasoning points
        """)
    
    # File upload
    st.header("📁 Upload Grant Documents")
    uploaded_files = st.file_uploader(
        "Choose grant document files",
        type=['pdf', 'docx', 'doc', 'txt'],
        accept_multiple_files=True,
        help="Upload one or more grant documents for classification"
    )
    
    if uploaded_files:
        st.success(f"✅ {len(uploaded_files)} file(s) uploaded")
        
        # Process button
        if st.button("🚀 Classify Documents", type="primary"):
            # Progress tracking
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            results = []
            
            for idx, uploaded_file in enumerate(uploaded_files):
                status_text.text(f"Processing: {uploaded_file.name} ({idx + 1}/{len(uploaded_files)})")
                
                # Save uploaded file temporarily
                temp_path = f"temp_{uploaded_file.name}"
                with open(temp_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())
                
                # Extract text
                with st.spinner(f"Extracting text from {uploaded_file.name}..."):
                    document_text = extract_text(temp_path)
                
                if document_text:
                    # Classify document
                    with st.spinner(f"Classifying {uploaded_file.name}..."):
                        result = classify_document_with_claude(document_text, uploaded_file.name)
                    
                    if result:
                        results.append({
                            "name": uploaded_file.name,
                            "result": result
                        })
                else:
                    st.error(f"Failed to extract text from {uploaded_file.name}")
                
                # Update progress
                progress_bar.progress((idx + 1) / len(uploaded_files))
            
            status_text.text("✅ Classification complete!")
            progress_bar.empty()
            status_text.empty()
            
            # Display results
            if results:
                st.header("📊 Classification Results")
                
                # Summary statistics
                col1, col2, col3 = st.columns(3)
                respond_count = sum(1 for r in results if r["result"]["classification"] == "RESPOND")
                flex_count = len(results) - respond_count
                
                with col1:
                    st.metric("Total Documents", len(results))
                with col2:
                    st.metric("RESPOND", respond_count)
                with col3:
                    st.metric("FLEX", flex_count)
                
                st.markdown("---")
                
                # Display individual results
                for item in results:
                    display_classification_result(item["result"], item["name"])
                
                # Export option
                st.header("💾 Export Results")
                export_data = {
                    "timestamp": datetime.now().isoformat(),
                    "total_documents": len(results),
                    "summary": {
                        "RESPOND": respond_count,
                        "FLEX": flex_count
                    },
                    "documents": results
                }
                
                json_str = json.dumps(export_data, indent=2)
                st.download_button(
                    label="📥 Download Results as JSON",
                    data=json_str,
                    file_name=f"grant_classification_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                    mime="application/json"
                )
    else:
        # Instructions
        st.info("👆 Upload grant documents above to begin classification")
        
        # Example section
        with st.expander("📖 View Classification Criteria"):
            st.markdown("""
            ### RESPOND Signals
            - Multi-stage process (LOI → Full Proposal)
            - External validation required (IRB, regulatory approvals)
            - Professional service providers required
            - Mandatory quantitative metrics and baselines
            - Expert peer review evaluation
            - Quarterly reporting and intensive compliance
            - 7+ original content attachments required
            - Writing burden > 4,000 words
            
            ### FLEX Signals
            - Single-stage submission
            - Document < 8 pages with simple prompts
            - < 3 content-creation attachments
            - Applicant knowledge sufficient
            - Qualitative outcomes acceptable
            - Staff or community review
            - Final report only
            - Explicit welcome to new/small organizations
            
            ### Neutral Factors (Not Used for Classification)
            - Standard financial attachments (P&L, Balance Sheet, Audits)
            - Signatures requirements
            - Submission method (email vs portal)
            """)


if __name__ == "__main__":
    main()
