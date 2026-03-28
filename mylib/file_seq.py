import glob
import os
import re


def make_filename_by_seq(dirName, fileName, seq_digit=3):  # 連番3けた
    fileName_without_ext, ext = os.path.splitext(fileName)  # 拡張子を分離

    pattern = f"{fileName_without_ext}_([0-9]*){ext}"  # キャプチャグループ1:_以下の数字文字列
    prog = re.compile(pattern)  # 検索文字列定義

    files = glob.glob(os.path.join(dirName, f"{fileName_without_ext}_[0-9]*{ext}"))  # ファイル一覧取得

    max_seq = -1
    for f in files:
        m = prog.match(os.path.basename(f))
        if m:
            max_seq = max(max_seq, int(m.group(1)))  # キャプチャグループ1から最大値を取得

    new_filename = f"{fileName_without_ext}_{max_seq + 1:0{seq_digit}}{ext}"

    return new_filename


# テスト実行
if __name__ == "__main__":
    download_path = os.path.join(os.getcwd(), "temp")
    new_name = make_filename_by_seq("./data", "test.txt")
    print(f"\n  {new_name}")
