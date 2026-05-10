import json
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

def generate_pdf():
    # Load data
    with open('/home/user/OpenClawTrainer/workspace/med_interactions/drugs.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    doc = SimpleDocTemplate("MedInteractions_CheatSheet.pdf", pagesize=A4)
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'TitleStyle',
        parent=styles['Title'],
        fontSize=18,
        spaceAfter=12,
        textColor=colors.HexColor("#0056b3")
    )
    
    drug_style = ParagraphStyle(
        'DrugStyle',
        parent=styles['Heading2'],
        fontSize=14,
        spaceBefore=12,
        spaceAfter=6,
        textColor=colors.black
    )

    elements = []
    elements.append(Paragraph("💊 MedCheck ER: Interaction Cheat Sheet", title_style))
    elements.append(Paragraph("Quick reference for common acute care medications. Red = Flag Immediately.", styles['Normal']))
    elements.append(Spacer(1, 12))

    for drug in data['drugs']:
        elements.append(Paragraph(f"{drug['name']} ({drug['class']})", drug_style))
        
        # Drug-Drug Table
        if drug['interactions']['drug']:
            drug_data = [["Interaction", "Severity", "Effect"]]
            for inter in drug['interactions']['drug']:
                drug_data.append([inter['with'], inter['severity'].upper(), inter['effect']])
            
            t = Table(drug_data, colWidths=[120, 80, 250])
            t.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#0056b3")),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
                ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ]))
            
            # Apply severity colors to the severity column
            for i, row in enumerate(drug_data[1:], 1):
                sev = row[1].lower()
                if sev == 'red':
                    t.setStyle(TableStyle([('TEXTCOLOR', (1, i), (1, i), colors.red)]))
                elif sev == 'yellow':
                    t.setStyle(TableStyle([('TEXTCOLOR', (1, i), (1, i), colors.orange)]))
                elif sev == 'green':
                    t.setStyle(TableStyle([('TEXTCOLOR', (1, i), (1, i), colors.green)]))
            
            elements.append(t)
            elements.append(Spacer(1, 6))

        # Drug-Food Table
        if drug['interactions']['food']:
            food_data = [["Food/Drink", "Severity", "Effect"]]
            for inter in drug['interactions']['food']:
                food_data.append([inter['with'], inter['severity'].upper(), inter['effect']])
            
            ft = Table(food_data, colWidths=[120, 80, 250])
            ft.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#6c757d")),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
                ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ]))

            for i, row in enumerate(food_data[1:], 1):
                sev = row[1].lower()
                if sev == 'red':
                    ft.setStyle(TableStyle([('TEXTCOLOR', (1, i), (1, i), colors.red)]))
                elif sev == 'yellow':
                    ft.setStyle(TableStyle([('TEXTCOLOR', (1, i), (1, i), colors.orange)]))
                elif sev == 'green':
                    ft.setStyle(TableStyle([('TEXTCOLOR', (1, i), (1, i), colors.green)]))
            
            elements.append(ft)
            elements.append(Spacer(1, 12))

    doc.build(elements)

if __name__ == "__main__":
    generate_pdf()
