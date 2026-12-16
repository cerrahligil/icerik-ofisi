python3 gen.py ekran && node pdf.js duvar_ekran.html Kendi_Saatim_2027_Duvar.pdf
python3 gen.py matbaa && node pdf.js duvar_matbaa.html ham.pdf && gs -q -o Kendi_Saatim_2027_Duvar_MATBAA.pdf -sDEVICE=pdfwrite -dNoOutputFonts -dPDFSETTINGS=/prepress ham.pdf && rm ham.pdf
