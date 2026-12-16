from pypdf import PdfReader, PdfWriter
r=PdfReader("Kendi_Saatim_2027_MATBAA.pdf")
# yaprak: (ön, arka) — arka yüz kafa kafaya (üst kenar = spiral kenarı)
order=[0,13, 1,12, 2,11, 3,10, 4,9, 5,8, 6,7]
w=PdfWriter()
for i in order: w.add_page(r.pages[i])
w.write("Kendi_Saatim_2027_MATBAA_Cift_Tarafli.pdf")
