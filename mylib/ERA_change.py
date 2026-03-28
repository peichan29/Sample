import datetime

# 和暦情報
ERA_DICT = {
    "令和": datetime.datetime(2019, 5, 1),
    "平成": datetime.datetime(1989, 1, 8),
    "昭和": datetime.datetime(1926, 12, 25),
}


# 西暦→和暦変換関数
def to_wareki(date_obj, op):
    if ERA_DICT["令和"] <= date_obj:
        era_start = ERA_DICT["令和"]
        if op == 0:
            era = "令和"
        else:
            era = "R"
    elif ERA_DICT["平成"] <= date_obj:
        era_start = ERA_DICT["平成"]
        if op == 0:
            era = "平成"
        else:
            era = "H"
    elif ERA_DICT["昭和"] <= date_obj:
        era_start = ERA_DICT["昭和"]
        if op == 0:
            era = "昭和"
        else:
            era = "S"
    jp_year = date_obj.year - era_start.year + 1
    return f"{era},{jp_year},{date_obj.month},{date_obj.day}"


# 和暦→西暦変換関数
def to_seireki(era, year):
    era_start = ERA_DICT[era]
    jp_year = era_start.year + year - 1
    return str(jp_year)


# テスト実行
if __name__ == "__main__":
    print(to_wareki(datetime.datetime.strptime("2019/5/1", "%Y/%m/%d"), 0))  # -> 平成31年4月30日
    print(to_wareki(datetime.datetime(2019, 4, 30), 0))  # -> 平成31年4月30日
    print(to_wareki(datetime.datetime(2019, 5, 1), 0))  # -> 令和1年5月1日
    print(to_seireki("平成", 31))  # -> 2019年
    print(to_seireki("令和", 1))  # -> 2019年
