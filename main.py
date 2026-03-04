# PDF Merger
# This script merges multiple PDF files into a single combined PDF.
# Add the PDF filenames to the list below in the order you want them merged.

from PyPDF2 import PdfMerger

# List your PDF filenames here in the order you want them merged
pdfs = ["one.pdf", "two.pdf", "three.pdf"]

# Create a PdfMerger object
merger = PdfMerger()

# Append each PDF to the merger
for pdf in pdfs:
    merger.append(pdf)
    print(f"  Added: {pdf}")

# Write the merged result to a new output file
merger.write("merged.pdf")
merger.close()

print("\n✅ PDFs merged successfully → merged.pdf")