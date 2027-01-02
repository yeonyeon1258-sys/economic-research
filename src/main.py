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
#function

def make_search_url(company):
    keyword = quote(company)
    url ="https://news.google.com/rss/search?q=" + keyword + "&hl=ko&gl=KR&ceid=KR:ko"
    return url

def make_news_list(entries):
    picked = []
    for n in entries:
        news = {"date": n["published"], "title": n["title"], "source": n["source"]["title"], "link": n["link"]}
        picked.append(news)

    return picked

def save_csv(filename, news_list):
    with open(filename, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["date", "source", "title", "link"])
        writer.writeheader()
        for n in news_list:
            writer.writerow(n)
#1.1.0
def get_page(key, corp_code, start, end, page):
    url = "https://opendart.fss.or.kr/api/list.json" + "?crtfc_key=" + key + "&corp_code=" + corp_code + "&bgn_de=" + start + "&end_de=" + end + "&page_no=" + str(page) + "&page_count=" + "100" 
    with urllib.request.urlopen(url) as res:
        data = json.loads(res.read())
    
    return data
#1.1.1
def get_all_reports(key, corp_code, start, end):
    try:
        first = get_page(key, corp_code, start, end, 1)
    except OSError:
        print("인터넷 연결을 확인하세요.")
        return None, 0

    if first["status"] == "013":
            return [], 0
    elif first["status"] != "000":
        print(first["message"])
        return None, 0
    
    result = first["list"]
    for page in range(2, first["total_page"] + 1):
        try:
            data = get_page(key, corp_code, start, end, page)
        except OSError:
            print(page, "쪽에서 연결이 끊겼어요")
            break
        if data["status"] != "000":
            print(data["message"])
            break
        result = result + data["list"]
    return result, first["total_count"]


#page_count 페이지 당 건수 기본값: 10, 최대값: 100
#page_no 페이지 번호(1~n) 기본값: 1
def make_report_list(entries):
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

#run
#1.1
load_dotenv()
key = os.getenv("DART_API_KEY")
#1.0
company = input("기업 이름을 입력하세요: ")
url = make_search_url(company)    
feed = feedparser.parse(url)        
news = make_news_list(feed.entries)
today = str(date.today())
filename = "output/" + company + "_" + today + ".csv"
save_csv(filename, news)
print("저장 완료: " + str(len(news)) + "건") 

corp_code = input("고유번호를 입력하세요: ")
start = input("시작일(YYYYMMDD): ")
end = input("마감일(YYYYMMDD): ")
report_file = "output/" + company + "_공시_" + start + "_" + end 

reports, total = get_all_reports(key, corp_code, start, end)
if reports is None:
    print("공시를 받지 못했어요. 키와 고유번호를 확인하세요.")
else:
    if len(reports) < total:
        report_file = report_file + "_" + str(len(reports)) + "-" + str(total) 
    report_file = report_file + ".csv"
    rows = make_report_list(reports)
    save_reports(rows, report_file)
    print("[" + str(len(reports)) + "/" + str(total) + "]", report_file)