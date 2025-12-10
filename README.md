# AI Model as a Service

This project exposes a trained AI / ML model as a REST API so that any application can send a request and get a prediction back.

## Tech Stack
- Python
- TensorFlow / Keras
- Flask (REST API)
- Docker
- (Optional) Google Cloud Run for deployment

## What this service does
- Loads a pre-trained ML / DL model (e.g. image classifier / text classifier).
- Provides a `/predict` endpoint.
- Accepts input (e.g. JSON or image) and returns a prediction and confidence score.

## Example API Design
**Endpoint:** `POST /predict`

**Request (JSON):**
```json
{
  "input_data": [...]
}
```

**Response:**
```json
{
  "prediction": "class_name",
  "confidence": 0.97
}
```

## How to run (local dev)
```bash
pip install -r requirements.txt
python app.py
```

The API will be available at `http://127.0.0.1:5000` by default.

## Next steps / TODO
- Add your actual trained model file.
- Implement the real preprocessing logic.
- Add error handling and logging.
- Push Docker image and deploy to cloud.
