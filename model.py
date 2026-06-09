def predict_health(glucose, haemoglobin, cholesterol):

    if glucose > 140:
        return "Diabetes Risk"

    elif cholesterol > 200:
        return "Heart Disease Risk"

    elif haemoglobin < 12:
        return "Low Haemoglobin Risk"

    else:
        return "Healthy"