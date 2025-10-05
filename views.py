from django.shortcuts import render
import pickle
import numpy as np
def home(request):
    return render(request, 'index.html')

def getPredictions(EEG1,EEG2,EEG3,EEG4,EEG5,EEG6,EEG7,EEG8,EEG9):
    #model = pickle.load(open('ml_model.sav', 'rb'))
    model = pickle.load(open('RandomForest.pkl','rb'))
   

    prediction = model.predict(np.array([[EEG1,EEG2,EEG3,EEG4,EEG5,EEG6,EEG7,EEG8,EEG9]]))
    
    if prediction == 0:
        return 'negative'
    elif prediction == 1:
        return 'neutral'
    elif prediction == 2:
        return 'positive'
    else:
        return 'error'

def result(request):
    EEG1 = float(request.GET['mean_1_a'])
    EEG2 = float(request.GET['mean_2_a'])
    EEG3 = float(request.GET['mean_3_a'])
    EEG4 = float(request.GET['mean_4_a'])
    EEG5 = float(request.GET['mean_d_0_a'])
    EEG6 = float(request.GET['mean_d_1_a'])
    EEG7 = float(request.GET['mean_d_2_a'])
    EEG8 = float(request.GET['mean_d_3_a'])
    EEG9 = float(request.GET['mean_d_4_a'])

    result = getPredictions(EEG1,EEG2,EEG3,EEG4,EEG5,EEG6,EEG7,EEG8,EEG9)

    return render(request, 'result.html', {'result': result})
