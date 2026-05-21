# 모듈을 읽어 들입니다.
from urllib import request
from bs4 import BeautifulSoup

url = "https://www.kma.go.kr/weather/forecast/mid-term-rss3.jsp?stnId=108"

# urlopen() 함수로 기상청의 전국 날씨를 읽습니다.
target = request.urlopen(url)

# BeautifulSoup을 사용해 웹 페이지를 분석합니다.
soup = BeautifulSoup(target, "html.parser")

# location 태그를 찾습니다.
for location in soup.select("location"):

    # 내부의 city, wf, tmn, tmx 태그를 찾아 출력합니다.

    city = location.select_one("city").text

    print("도시:", city)

    for data in location.select("data"):

        wf = data.select_one("wf").text
        tmn = data.select_one("tmn").text
        tmx = data.select_one("tmx").text

        print("날씨:", wf)
        print("최저:", tmn)
        print("최고:", tmx)
        print("-" * 20)