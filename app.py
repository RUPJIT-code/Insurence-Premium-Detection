from fastapi.responses import JSONResponse
from fastapi import FastAPI, HTTPException, Request
from fastapi.templating import Jinja2Templates
from schema.user_input import UserInput
from schema.predict_response import PredictionResponse
from model.predict import predict_output,model,MODEL_VERTION

app=FastAPI()

templates = Jinja2Templates(directory="templates")

# @app.get('/')
# def home():
#     return {'message':'Insurance Premium Prediction API'}

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(
    request=request,
    name="index.html"
)

@app.get('/health')
def health_check():
    return {'status':'OK','version':MODEL_VERTION,'model_loaded':model is not None}
    
@app.post('/predict',response_model=PredictionResponse)
def predict_premium(data: UserInput):
    user_input = {
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation}

    try:
        prediction = predict_output(user_input)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=f'Input values could not be processed by model: {exc}') from exc
    return JSONResponse(status_code=200, content={'response': prediction})