import requests

# 1. 定义你的API密钥和想要查询的城市
API_KEY = "b8f75bb31e0bbc0595666c4d1ce06565"  # 非常重要：请替换成你自己的密钥！
CITY_NAME = "Chengdu"  # 你可以改成任何城市，比如 "Beijing", "New York", "Tokyo"

# 2. 构建请求URL
#    - units=metric 表示使用公制单位（摄氏度），如果不加则默认是开尔文温度
#    - lang=zh_cn 可以让天气描述返回中文（可选）[citation:3]
url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY_NAME}&appid={API_KEY}&units=metric&lang"

# 3. 发送请求并获取响应
try:
    response = requests.get(url)
    response.raise_for_status()  # 检查请求是否成功（状态码200）

    # 4. 解析返回的JSON数据
    weather_data = response.json()

    # 5. 从解析后的数据中提取所需信息
    #    根据任务要求，我们提取天气、湿度、压力，再额外加几个字段凑够5-7个
    city = weather_data['name']
    weather_description = weather_data['weather'][0]['description']
    temperature = weather_data['main']['temp']
    feels_like = weather_data['main']['feels_like']  # 体感温度
    humidity = weather_data['main']['humidity']
    pressure = weather_data['main']['pressure']
    wind_speed = weather_data['wind']['speed']

    # 6. 结构化输出（这里用了简单的打印，你可以用表格或其他格式）
    print(f"====== weather information of {city}  ======")
    print(f"weather description：{weather_description}")
    print(f"temperature：{temperature}°C")
    print(f"feels like：{feels_like}°C")
    print(f"humidity：{humidity}%")
    print(f"pressure：{pressure} hPa")
    print(f"wind_speed：{wind_speed} m/s")
    print("=" * 45)

# 7. 错误处理：如果城市名错误或网络问题，给出友好提示 [citation:6]
except requests.exceptions.HTTPError as http_err:
    if response.status_code == 404:
        print(f"错误：找不到城市 '{CITY_NAME}'，请检查城市名是否正确。")
    else:
        print(f"HTTP错误 occurred: {http_err}")
except Exception as err:
    print(f"发生了一个错误: {err}")