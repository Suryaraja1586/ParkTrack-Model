# Parkinson's CDT Project

A web-based system to digitize and analyze Clock Drawing Tests (CDTs) for Parkinson's Disease assessment using Roboflow's Inference SDK.

## Folder Structure

parkinsons-cdt-project/├── backend/│   ├── app.py│   ├── requirements.txt│   └── temp/├── frontend/│   ├── index.html│   ├── static/│   │   └── p5.min.js│   └── css/│       └── styles.css├── README.md└── .gitignore

## Prerequisites
- Python 3.8+
- Node.js (optional, for alternative frontend serving)
- Download `p5.min.js` from https://cdnjs.cloudflare.com/ajax/libs/p5.js/1.4.2/p5.min.js and place it in `frontend/static/`.

## Setup Instructions
1. **Backend Setup**:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt


Run Backend:
python app.py

Backend runs on http://localhost:5000.

Run Frontend:
cd frontend
python -m http.server 8000

Access the web app at http://localhost:8000.


Usage

Draw a Clock: Click and drag on the canvas to draw a clock.
Upload an Image: Use the file input to upload a CDT image.
Analyze: Click "Analyze Drawing" or "Process Uploaded Image" to send the image to the backend, which processes it via Roboflow.
View Results: Results appear in the "Results" section below the canvas.

Notes

Ensure the Roboflow API key in app.py is valid.
The backend creates a temp/ folder for temporary image storage.
Update the frontend to parse Roboflow output based on your custom-workflow results.


