import pickle
import pandas as pd

#Import the ML Model
with open ('model/model.pkl','rb') as f:
    model=pickle.load(f)
# ML Flow
MODEL_VERTION='1.0.0'
# Get class labels from model (important for matching probabilities to class names)
class_labels=model.classes_.tolist()

def predict_output(user_input:dict):

    df=pd.DataFrame([user_input])
    # Predict the class
    predicted_class=model.predict(df)[0]

    # Get probability for all classes
    probability=model.predict_proba(df)[0]
    confidence=max(probability)

    # Create mapping: {class_name: probablity}
    class_probs=dict(zip(class_labels,map(lambda p: round(p,4),probability)))
    return {'predicted_category':predicted_class,
            'confidence':round(confidence,4),
            'class_probabilities':class_probs}

    # input_df=pd.DataFrame([user_input])
    # output=model.predict(input_df)[0]
    # return output