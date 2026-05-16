def explain_forecast(prediction):

    if prediction > 200:
        return "High carbon forecast due to increasing energy consumption."

    elif prediction > 120:
        return "Moderate sustainability risk detected."

    else:
        return "Environmental performance remains stable."