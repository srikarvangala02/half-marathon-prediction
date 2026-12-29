def predict_time(known_minutes, known_miles, target_miles):
    # new time = old time * (new distance / old distance) ** 1.06
    # This is a well-known formula by Peter Riegel for predicting a race time from shorter runs
    predicted_time = known_minutes * (target_miles / known_miles) ** 1.06
    return predicted_time
    
known_minutes = 30 + 7 / 60   # 30:07 from my 12/15 run

prediction = predict_time(known_minutes, 3.1, 13.1)
print(prediction)