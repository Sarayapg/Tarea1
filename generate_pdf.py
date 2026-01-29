from fpdf import FPDF
import os

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, 'VB.NET Console Application Code', 0, 1, 'C')

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

def create_pdf(file_path, output_pdf):
    pdf = PDF()
    pdf.add_page()
    pdf.set_font("Courier", size=10)

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            for line in lines:
                pdf.cell(0, 5, txt=line.encode('latin-1', 'replace').decode('latin-1'), ln=1)
        
        pdf.output(output_pdf)
        print(f"PDF created successfully: {output_pdf}")
    except Exception as e:
        print(f"Error creating PDF: {e}")

if __name__ == "__main__":
    create_pdf("Module1.vb", "Code_Report.pdf")
