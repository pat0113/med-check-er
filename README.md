# MedCheck ER 🏥

A lightweight, offline-first Progressive Web App (PWA) for nursing staff to quickly check medication and food interactions at the nursing station.

## 🚀 Features
- **Offline First**: Works without internet once loaded (via Service Workers).
- **Fast Search**: Instant lookup of medications and their interactions.
- **Clinical Severity**: Color-coded interactions (Red = Flag Immediately).
- **Cheat Sheet**: Automated PDF generation for physical reference.

## 🛠️ Tech Stack
- HTML5 / CSS3 / Vanilla JavaScript
- JSON (Data storage)
- Python (PDF generation via ReportLab)

## 🤝 Contributing (for Jocelyn & others)
The heart of the app is the `drugs.json` file. To add or update medication data:

1. **Open `drugs.json`**.
2. **Add a new drug object** following this format:
   ```json
   {
     "id": "drug-id",
     "name": "Common Name",
     "generic": "generic name",
     "class": "Drug Class",
     "interactions": {
       "drug": [
         {"with": "Other Drug", "severity": "red|yellow|green", "effect": "Description of risk"},
       ],
       "food": [
         {"with": "Food/Drink", "severity": "red|yellow|green", "effect": "Description of risk"},
       ]
     }
   }
   ```
3. **Commit and Push** your changes.

## 📄 Generating the PDF
To update the physical cheat sheet after adding new drugs:
```bash
pip install reportlab
python3 generate_pdf.py
```
