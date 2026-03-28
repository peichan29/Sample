"""[元データ]フォルダのpdfを結合"""

from pathlib import Path

import pypdf

p_temp = Path("./元データ")
input_file = list(p_temp.glob("*.pdf"))

writer = pypdf.PdfWriter()
for _file in input_file:
    writer.append(_file)

workFile = "./allpdf.pdf"
writer.write(workFile)
writer.close()
