import pandas as pd

class SeoulWeather:
    
    def __init__(
        self,
        month,
        avg_temp,
        max_temp,
        min_temp,
        rainfall,
        humidity
    ):
        self.month = month
        self.avg_temp = avg_temp
        self.max_temp = max_temp
        self.min_temp = min_temp
        self.rainfall = rainfall
        self.humidity = humidity

    def __str__(self):
        return(
            f"{self.month} | "
            f"평균:{self.avg_temp}℃ | "
            f"최저:{self.max_temp}℃ | "
            f"최저:{self.min_temp}℃ | "
            f"강수량:{self.rainfall}mm | "
            f"습도:{self.humidity}%"
    )

df = pd.read_excel("Question/Q16_class/seoul_weather_2026.xlsx")

weather_list = []

for index, row in df.iterrows():

    weather = SeoulWeather(
        row["월"],
        row["평균기온(°C)"],
        row["최고기온(°C)"],
        row["최저기온(°C)"],
        row["강수량(mm)"],
        row["습도(%)"]
    )

    weather_list.append(weather)

for weather in weather_list:
    print(weather)