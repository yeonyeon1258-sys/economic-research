#import
import csv
import feedparser
from urllib.parse import quote
from datetime import date
#1.1
import os
import json
import urllib.request
from dotenv import  load_dotenv

load_dotenv()
key = os.getenv("DART_API_KEY")

def get_page(key, corp_code, start, end, page):
    url = "https://opendart.fss.or.kr/api/list.json" + "?crtfc_key=" + key + "&corp_code=" + corp_code + "&bgn_de=" + start + "&end_de=" + end + "&page_no=" + str(page) + "&page_count=" + "10"   # 기존 url + page_no, page_count는 시험용으로 "10"
    with urllib.request.urlopen(url) as res:
        data = json.loads(res.read())
    
    return data

#first = get_page(key, "01867758", "20260101", "20261220", 1)
#print(first["total_count"],first["total_page"])
#print(len(first["list"]))
    
#last = get_page(key, "01867758","20260101", "20261220", 9)
#print(len(last["list"]))

def get_all_reports(key, corp_code, start, end):
    first = get_page(key, corp_code, start, end, 1)

    if first["status"] == "013":
        return [], 0
    elif first["status"] != "000":
        print(first["message"])
        return None, 0

    result = first["list"]
    for page in range(2, first["total_page"] + 1):
        try:
            if page == 3:
                raise OSError("연습용 끊김")
            data = get_page(key, corp_code, start, end, page)
        except OSError:
            print(page, "쪽에서 연결이 끊겼어요")
            break
        result = result + data["list"]
    return result, first["total_count"]


reports, total = get_all_reports(key, "01867758", "20260101", "20261220")

if reports is None:
    print("공시를 받지 못했어요.")
else:
    report_file = "output/한화비전_공시_20260101_20261220"
    if len(reports) < total:
        report_file = report_file + "_" + str(len(reports)) + "-" + str(total)
    report_file = report_file + ".csv"
    print("[" + str(len(reports)) + "/" + str(total) + "]", report_file)