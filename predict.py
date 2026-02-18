import joblib
import numpy as np

def show_number(num,num1,num2,num3,num4):
    #"Off-Cutter"
    #"Leg-Spin"
    #"Off-Spin"
    #"In-Swing"
    #"Out-Swing"
    
    if num4 == "Leg-Cutter":
        num5 = 1
        num6 = 0
        num7 = 0
        num8 = 0

    elif num4 == "Leg-Spin":
        num5 = 0
        num6 = 1
        num7 = 0
        num8 = 0
    elif num4 == "Off-Cutter":
        num5 = 0
        num6 = 0
        num7 = 1
        num8 = 0
    elif num4 == "Straight":
        num5 = 0
        num6 = 0
        num7 = 0
        num8 = 1
    else:
        num5 = 0
        num6 = 0
        num7 = 0
        num8 = 0

    new_input = np.array([[num,num1,num2,num3,num5,num6,num7,num8]])
    #print("Number received from NetLogo:", num,num1,num2,num3,num5,num6,num7,num8)

    model = joblib.load(r"C:\Users\Admin\Desktop\New folder\cricket_model.joblib")

    # Example: Data for one delivery (features like speed, angle, etc.)
    # Ensure the number of features matches your training data X
    new_input = np.array([[num,num1,num2,num3,num5,num6,num7,num8]]) 

    # Predict the class (0 or 1, or 'Miss'/'Wicket')
    prediction = model.predict(new_input)

    # If you encoded your labels manually as {'Miss': 0, 'Wicket': 1}:
    label_map = {0: 'Miss', 1: 'Wicket'}
    #print(f"Result: {label_map[prediction[0]]}")

    return f"Predicted Result: {label_map[prediction[0]]}"

#print(show_number(0.1, -0.04, 17.1, -6, 'Leg-Spin'))