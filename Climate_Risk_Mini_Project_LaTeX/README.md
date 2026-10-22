# Climate Risk and Management Prediction - LaTeX Project

This repository contains the complete LaTeX source code, figures, bibliography, and compiled PDF report for the **Climate Risk and Management Prediction** mini-project report (SIES Graduate School of Technology, Department of Computer Engineering, Academic Year 2026–27).

---

## Project Structure

```text
Climate_Risk_Mini_Project_LaTeX/
│
├── main.tex                 # Master LaTeX document combining all chapters and front/back matter
├── references.bib           # Complete BibTeX bibliography database
├── README.md                # Compilation instructions and project overview
├── conversion_notes.txt     # Detailed audit of content preservation and notes
│
├── chapters/                # Individual chapter source files
│   ├── chapter1.tex         # Chapter 1: Introduction
│   ├── chapter2.tex         # Chapter 2: Literature Survey
│   ├── chapter3.tex         # Chapter 3: Proposed System
│   ├── chapter4.tex         # Chapter 4: Design and Methodology
│   ├── chapter5.tex         # Chapter 5: Results and Discussions
│   └── chapter6.tex         # Chapter 6: Conclusion and Future Scope
│
├── figures/                 # All original report figures, diagrams, UI screenshots, and certificates
│   ├── image1.jpeg          # SIES GST Cover Page Logo
│   ├── image2.png           # Figure 3.1: System Architecture
│   ├── image3.png           # Figure 4.1: ER Diagram
│   ├── image4.png           # Figure 4.2: UML Activity Diagram
│   ├── image5.png           # Figure 4.3: Level 1 DFD
│   ├── image6.png           # Figure 5.1: Dashboard & GIS Map
│   ├── image7.png           # Figure 5.2: Interactive GIS Risk Map
│   ├── image8.png           # Figure 5.3: Climate Risk Prediction and AI Analysis
│   ├── image9.png           # Figure 5.4: Report Generation Screenshot
│   ├── image10.png          # Figure 5.5: Login Interface
│   ├── image11.png          # Figure 5.5: Registration Interface
│   ├── image12.png          # Figure 5.6: Navigation Bar with Profile and Logout
│   ├── image13.jpeg         # DrillBit Plagiarism Report Scan
│   ├── image14.jpeg         # Project Certificate 1
│   ├── image15.jpeg         # Project Certificate 2
│   ├── image16.jpeg         # Project Certificate 3
│   └── image17.jpeg         # Project Certificate 4
│
└── output/
    └── Climate_Risk_Mini_Project_Report.pdf   # Final compiled PDF document
```

---

## How to Compile the Report

### Option 1: Using Tectonic (Recommended, Self-Contained)
Tectonic downloads all required packages automatically without manual TeX Live configuration:

```bash
tectonic main.tex -o output
```
This produces `output/main.pdf` (or `Climate_Risk_Mini_Project_Report.pdf`).

### Option 2: Using pdfLaTeX / XeLaTeX
If using TeX Live, MiKTeX, or MacTeX:

```bash
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
```
Running twice resolves all cross-references, table of contents, and page numbering.

### Option 3: Using Overleaf
1. Upload the entire `Climate_Risk_Mini_Project_LaTeX.zip` archive into Overleaf.
2. Ensure compiler is set to `pdfLaTeX` or `XeLaTeX`.
3. Set the main document to `main.tex`.
4. Click **Recompile**.

---

## Authors & Supervision
- **Students**:
  - Santhiya Murugesh (Roll No: 124A1142)
  - Akshata Sonsurkar (Roll No: 124A1157)
  - Shravani Desai (Roll No: 124A1153)
- **Supervisor**: Prof. Sunil K Punjabi
- **Institution**: Department of Computer Engineering, SIES Graduate School of Technology (Autonomous), Nerul, Navi Mumbai – 400706
