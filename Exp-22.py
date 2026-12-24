# Name: Rambha Mehta
# ERP No.: 11122
# Unit No.: 4

# Experiment 22: Weather Prediction using Humidity and Temperature

def predict_weather(humidity, temperature):
    if humidity > 70 and temperature > 30:
        return "Rainy"
    elif humidity < 50 and temperature > 25:
        return "Sunny"
    return "Cloudy"

print(predict_weather(80, 35))
print(predict_weather(30, 32))
print(predict_weather(60, 20))
