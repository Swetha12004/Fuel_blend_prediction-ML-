from flask import Flask, render_template, jsonify, request
from sqlalchemy import create_engine
import pandas as pd
import pickle

app = Flask(__name__)

username = "root"
password = "Password1"
host = "localhost"
database = "fuel_db"
engine = create_engine(f"mysql+pymysql://{username}:{password}@{host}/{database}")

# Load your trained model
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

# If you used a scaler, load it too
try:
    with open('scaler.pkl', 'rb') as f:
        scaler = pickle.load(f)
except FileNotFoundError:
    scaler = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/predictions')
def get_predictions():
    df = pd.read_sql("SELECT * FROM test_predictions", engine)
    pred_columns = [f'BlendProperty{i}' for i in range(1, 11)]
    df = df[pred_columns]  # Ensure correct order
    return jsonify(df.to_dict(orient='records'))

@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return jsonify({'message': 'No file uploaded'}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({'message': 'No selected file'}), 400
    try:
        df = pd.read_csv(file)
        # Drop ID or non-feature columns if present
        if 'ID' in df.columns:
            df = df.drop(columns=['ID'])
        # Ensure columns match model input
        # df = df[model.feature_names_in_]  # Uncomment if available
        if scaler:
            df_scaled = scaler.transform(df)
        else:
            df_scaled = df
        predictions = model.predict(df_scaled)
        pred_columns = [f'BlendProperty{i}' for i in range(1, 11)]  # Always 1 to 10
        pred_df = pd.DataFrame(predictions, columns=pred_columns)
        pred_df = pred_df[pred_columns]  # Explicitly set column order
        pred_df.to_sql("test_predictions", engine, if_exists="replace", index=False)
        return jsonify({'message': 'File uploaded! Predictions are shown below.'})
    except Exception as e:
        print("Error:", e)
        return jsonify({'message': f'Error: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True)