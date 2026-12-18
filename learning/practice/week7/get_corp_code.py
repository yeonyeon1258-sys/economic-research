import os
import urllib.request   # 주소에서 파일을 내려받는 내장 모듈
import zipfile          # 압축(zip) 파일을 푸는 내장 모듈
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("DART_API_KEY")

url = "https://opendart.fss.or.kr/api/corpCode.xml" + "?crtfc_key=" + key  # ← 직접: corpCode.xml 주소 + ?crtfc_key= + 키 (어제 make_url처럼)

urllib.request.urlretrieve(url, "data/corpCode.zip")   # 주소의 파일을 내려받아 이 이름으로 저장

with zipfile.ZipFile("data/corpCode.zip") as z:   # zip 파일을 열어서
    z.extractall("data")                         # data 폴더에 압축 풀기

print("완료")