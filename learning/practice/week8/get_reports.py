import os
import json
import urllib.request
from dotenv import  load_dotenv
import csv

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

#page_count 페이지 당 건수 기본값: 10, 최대값: 100
#page_no 페이지 번호(1~n) 기본값: 1
#print(len(reports)) 10

def make_lists(entries):
    rows = []
    for r in entries:
        rows.append({"date": r["rcept_dt"], "title": r["report_nm"].strip(), "rcept_no": r["rcept_no"]})
    return rows



def save_reports(reports, path):
    with open(path, "w", encoding="utf-8-sig", newline ="") as f:
        writer = csv.DictWriter(f, fieldnames=["date", "title", "rcept_no"])
        writer.writeheader()
        for n in reports:
            writer.writerow(n)

company = "한화비전"
start = "20261101"
end = "20261220"
path = "output"
filename = path + "/" + company + "_공시" + "_" + start + "_" + end + ".csv" 

reports = get_reports(key, "01867758", start, end)
print(len(reports), "건")

rows = make_lists(reports)
save_reports(rows, filename)
print(filename, "저장완료")