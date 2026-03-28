"""指定フォルダ内のpdfを結合"""

from pathlib import Path

import pypdf
from natsort import natsorted


def pdf_merge(inputdir: str, outputfile: str) -> bool:
    """pdf結合

    Args:
        inputdir (str): 元データのフォルダ
        outputfile (str): 出力ファイル名

    Returns:
        bool: 結合あり -> True
    """
    p_temp = Path(inputdir)
    _filelist = list(p_temp.glob("*.pdf"))
    if len(_filelist) > 0:
        input_file = natsorted(_filelist)
        writer = pypdf.PdfWriter()
        for _file in input_file:
            writer.append(_file)
        writer.write(outputfile)
        writer.close()
        return True
    else:
        return False


# テスト実行
if __name__ == "__main__":
    inputdir = "./元データ"
    outputfile = "./元データ/temp.pdf"
    pdf_merge(inputdir, outputfile)
