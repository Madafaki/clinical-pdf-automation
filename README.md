# Automated Clinical Triage System 

![Clinical Triage Dashboard](assets/demo_excel.png)

**Biomedical Data Pipeline | OCR & Risk Detection**

A Python-based automation tool designed to process unstructured medical records (PDFs), extract clinical metrics, and identify high-risk patients in real-time.

---

###  Key Features
* **Intelligent OCR:** Parses unformatted PDF medical records using `pdfplumber`.
* **Noise Filtering:** Uses robust **Regex** patterns to ignore legal footers, insurance metadata, and formatting noise.
* **Clinical Logic:** Automatically flags patients with **Hypertension, Hypoxia (SpO2 < 92%), or Fever** based on medical standards.
* **Data Merging:** Consolidates separate Admission and Vitals documents into a single Patient Master Record.
* **HIPAA Compliant Approach:** Designed to run locally (no cloud data transfer).

### Tech Stack
* **Python 3.10+**
* **Pandas:** Data manipulation and Excel export.
* **PDFPlumber:** Text extraction.
* **Regular Expressions (Re):** Pattern matching for vital signs.

###  Project Structure
* `generador_pdfs.py`: Generates a synthetic dataset of 50+ patients with realistic noise (legal text, randomized layouts) for testing.
* `extractor_triage.py`: The core engine. Scans the folder, classifies documents (Admission vs. Vitals), extracts data, and generates the Triage Dashboard.

###  How to Run
1.  **Install dependencies:**
    ```bash
    pip install pandas pdfplumber fpdf openpyxl
    ```
2.  **Generate Test Data:**
    ```bash
    python generador_pdfs.py
    ```
    *(This will create 100 synthetic PDF files in `input_pdfs/`)*

3.  **Run the Extractor:**
    ```bash
    python extractor_triage.py
    ```
4.  **Check Results:**
    Open `output_data/Triaje_Clinico_V2.xlsx` to see the flagged patients.

---
*Developed by Agustín Chávez - Biomedical Engineer & Data Analyst*