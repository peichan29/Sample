from logging import DEBUG  # noqa: F401, I001
from logging import INFO  # noqa: F401
from logging import Formatter  # noqa: F401
from logging import ERROR, StreamHandler, getLogger, handlers


def set_logger():
    # 全体のログ設定
    # ファイルに書き出す。ログが1000KB溜まったらバックアップにして新しいファイルを作る。
    root_logger = getLogger()
    root_logger.setLevel(ERROR)
    stream_handler = StreamHandler()
    rotating_handler = handlers.RotatingFileHandler(
        r"./log/app.log", mode="a", maxBytes=1000 * 1024, backupCount=3, encoding="utf-8"
    )
    format = Formatter("%(asctime)s : %(levelname)s : %(filename)s - %(message)s")
    rotating_handler.setFormatter(format)
    root_logger.addHandler(rotating_handler)
    stream_handler.setFormatter(format)
    root_logger.addHandler(stream_handler)
