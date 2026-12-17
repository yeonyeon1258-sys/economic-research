import os                       # 컴퓨터 환경(환경 변수)을 다루는 내장 모듈
from dotenv import load_dotenv  # 어제 설치한 python-dotenv에서 .env를 읽는 함수만 가져오기

load_dotenv()                   # .env 파일을 찾아서 그 안의 "이름=값"을 환경 변수로 올려 둠
key = os.getenv("DART_API_KEY") # 그중 DART_API_KEY 값을 꺼내기 (없으면 None)

print(key is None)
print(len(key))
print(key[:4] + '*' *36)
