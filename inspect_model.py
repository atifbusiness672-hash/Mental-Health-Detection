import pickle
import pandas as pd
import sklearn
import joblib

print(f"Sklearn version: {sklearn.__version__}")

file_path = r'c:\Users\SU\Desktop\projectFYP\depression_model (1).pkl'

try:
    print("Attempting to load with joblib...")
    model = joblib.load(file_path)
    print(f"Model loaded with joblib. Type: {type(model)}")
    
    if hasattr(model, 'steps'):
        print("Pipeline steps:")
        for name, step in model.steps:
            print(f"  - {name}: {type(step)}")
            if hasattr(step, 'get_feature_names_out'):
                try:
                    print(f"    Features: {len(step.get_feature_names_out())}")
                except:
                    pass
    
    if hasattr(model, 'n_features_in_'):
        print(f"Number of features expected: {model.n_features_in_}")
    
    if hasattr(model, 'feature_names_in_'):
        print(f"Feature names: {model.feature_names_in_}")

except Exception as e_joblib:
    print(f"Joblib failed: {e_joblib}")
    try:
        print("Attempting to load with pickle again (just in case)...")
        with open(file_path, 'rb') as f:
            model = pickle.load(f)
        print(f"Model loaded with pickle. Type: {type(model)}")
    except Exception as e_pickle:
        print(f"Pickle failed: {e_pickle}")
