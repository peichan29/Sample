"""JWNET 期限切れ通知メールより、マニフェスト番号等の情報を抽出"""

import configparser
import re

import pandas as pd
import win32com.client

# ロガー
from mylib.myLogger import DEBUG, INFO, getLogger, set_logger

config = configparser.ConfigParser()
config.read("./JWNET-mail-config.ini", encoding="utf-8")

set_logger()
logger = getLogger(__name__)
if config["DEFAULT"].getboolean("debug"):
    logger.setLevel(DEBUG)
else:
    logger.setLevel(INFO)

mail_address = config["SETTING"]["mail_address"]
Folder_name = config["SETTING"]["Folder_name"]
subFolder_name = config["SETTING"]["subFolder_name"]

logger.info("Outlookインスタンス化")
try:
    outlook = win32com.client.Dispatch("Outlook.Application").GetNamespace("MAPI")
except win32com.client.pywintypes.com_error as e:  # ty:ignore[unresolved-attribute]
    logger.error("Outlookが見つかりませんでした。適切にインストールされているか確認してください。")
    logger.error(f"エラーの詳細：{e}")

logger.info("メールフォルダ特定")
accounts = outlook.Folders
for account in accounts:
    if re.findall(mail_address, str(account)):
        folders = account.Folders
        for folder in folders:
            if re.findall(Folder_name, str(folder)):
                inbox = folder.Folders(subFolder_name)
                inbox_items = inbox.Items

logger.info("メール抽出")
content_list = []
for mail in inbox_items:
    if "期限切れ" in mail.subject:
        body = mail.Body.splitlines()
        for line in body:
            if "通知の種類" in line:
                kind = str(line).replace("通知の種類：", "")
            if "マニフェスト番号" in line:
                M_num = str(line).replace("マニフェスト番号：", "")
            if "通知日" in line:
                date1 = str(line).replace("通知日：", "")
            if "引渡し日" in line:
                date2 = str(line).replace("引渡し日：", "")
            if "排出事業場" in line:
                name = str(line).replace("排出事業場名称：", "")
        content_list.append(
            {
                "通知の種類": kind,
                "マニフェスト番号": M_num,
                "通知日": date1,
                "引渡し日": date2,
                "排出事業場": name,
            }
        )

logger.info("csv出力")
df_inbox = pd.DataFrame.from_dict(content_list, dtype=object)  # ty:ignore[invalid-argument-type]
df_inbox.to_csv("output_inbox.csv", encoding="utf-8_sig", index=False)
