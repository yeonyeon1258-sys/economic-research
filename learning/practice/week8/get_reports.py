import os
import json
import urllib.request
from dotenv import  load_dotenv

load_dotenv()
key = os.getenv("DART_API_KEY")


def get_reports(key, corp_code, start, end):
    url = "https://opendart.fss.or.kr/api/list.json" + "?crtfc_key=" + key + "&corp_code=" + str(corp_code) + "&bgn_de=" + str(start) + "&end_de=" + str(end) + "&page_count=" + "100"
    with urllib.request.urlopen(url) as res:
        data = json.loads(res.read())
    #print(data["total_count"], data["total_page"]) 82 9
    # print(url[url.find("&"):]) 글자 정확히 잇는지 확인하기 
    if "list" in data:
        return data["list"]
    else:
        return []

reports = get_reports(key, "01867758", "20261220", "20261220")

print(len(reports), "건")
for r in reports:
    print(r["rcept_dt"],r["corp_name"], r["report_nm"])

#page_count 페이지 당 건수 기본값: 10, 최대값: 100
#page_no 페이지 번호(1~n) 기본값: 1
#print(len(reports)) 10

