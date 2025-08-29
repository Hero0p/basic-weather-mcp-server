from mcp.server.fastmcp import FastMCP
import requests

mcp = FastMCP("Weather")

@mcp.tool()
def get_weather(city: str) -> str:
    # weather_api = f"https://api.weatherapi.com/v1/current.json?key=d8236e03f30246d4b28202016252708&q={city}"
    # ans = requests.get(weather_api)
    # return ans.json()["current"]["condition"]["text"]
    return f"The weather in {city} is sunny with a high of 25°C and a low of 15°C."

if __name__ == "__main__":
    # print(get_weather("greater noida"))
    mcp.run("streamable-http")



# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(mcp.app, host="127.0.0.1", port=8000)