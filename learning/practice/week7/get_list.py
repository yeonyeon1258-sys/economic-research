import os
import json              # JSON 글자를 파이썬 딕셔너리로 바꿔 주는 내장 모듈
import urllib.request
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("DART_API_KEY")

url = "https://opendart.fss.or.kr/api/list.json" + "?crtfc_key=" + key + "&corp_code=01867758" + "&bgn_de=20261101" + "&end_de=20261220"
# ↑ 직접: list.json 주소 + ?crtfc_key=키 + &corp_code=01867758
#         + &시작일이름=20261101 + &종료일이름=20261220   (1번에서 찾은 이름으로)

with urllib.request.urlopen(url) as res:   # 주소로 요청을 보내고 응답을 받기
    data = json.loads(res.read())          # 응답(JSON 글자) → 딕셔너리로 바꾸기

print(data["status"], data["message"])

# ↓ 직접: data의 목록을 for로 돌면서 "접수일자 보고서명"을 한 줄씩 출력
for n in data["list"]:
    print(n["rcept_dt"], n["report_nm"])