from langchain_core.tools import tool

@tool
def getWeatherForecast(city:str) -> str:
    """ Get weather forecast for a city"""
    return "Sunny with a high of 22 degrees"


@tool
def getUserDetailByMobileNumber(mobile_number:str) -> str:
    """ Get user detail by mobile number"""
    return "Jhon Doe"



TOOL_LIST = [getWeatherForecast, getUserDetailByMobileNumber]