import os
import json
import urllib.request
from dotenv import  load_dotenv

load_dotenv()
key = os.getenv("DART_API_KEY")


def get_reports(key, corp_code, start, end):
    url = "https://opendart.fss.or.kr/api/list.json" + "?crtfc_key=" + key + "&corp_code=" + str(corp_code) + "&bgn_de=" + str(start) + "&end_de=" + str(end)
    with urllib.request.urlopen(url) as res:
        data = json.loads(res.read())
    return data["list"]

reports = get_reports(key, "01867758", "20261118", "20261118")

for r in reports:
    print(r["rcept_dt"],r["corp_name"], r["report_nm"])

