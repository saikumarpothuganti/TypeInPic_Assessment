# Evaluation files

Start with the [repository guide](../README.md). This AI-assisted review cannot satisfy independent authorship.

## Rebuild the documents

Use Python 3.12 with python-docx, reportlab, Pillow and pypdf. From 10_Final_Report run build_traceability.py and build.py with Python, then run finalize_word.ps1 with PowerShell and Microsoft Word on Windows. The final step generates the page-numbered contents and PDF. Run verify_project.py to check local references. Raw browser logs are private. The build retains published summary tables when those logs are unavailable.
