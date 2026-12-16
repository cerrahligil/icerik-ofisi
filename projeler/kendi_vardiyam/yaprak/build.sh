set -e
python3 gen.py && python3 eko.py && python3 matbaa.py
node pdf.js && node pdf_eko.js && node pdf_matbaa.js
gs -q -o Kendi_Saatim_2027_MATBAA.pdf -sDEVICE=pdfwrite -dNoOutputFonts -dPDFSETTINGS=/prepress ham_matbaa.pdf
python3 cift.py
