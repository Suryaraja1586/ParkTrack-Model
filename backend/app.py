from flask import Flask, request, jsonify
from flask_cors import CORS
from inference_sdk import InferenceHTTPClient
from PIL import Image
import os
import logging

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend requests
logging.basicConfig(level=logging.DEBUG)

# Initialize Roboflow client for local inference server
CLIENT = InferenceHTTPClient(
    api_url="http://localhost:9001",  # Local inference server
    api_key="noLJPKaYO3d9EWpMn8U1"
)

# Valid CDT classes
VALID_CLASSES = [
    "0_no_clock",
    "1_severe_vis",
    "2_mod_vis_xhands",
    "3_hands_vis_errors",
    "4_minor_VIS_errors",
    "5_perfect_clock"
]

# Ensure temp directory exists
TEMP_DIR = os.path.join(os.getcwd(), "temp")
if not os.path.exists(TEMP_DIR):
    os.makedirs(TEMP_DIR)

@app.route('/process_image', methods=['POST'])
def process_image():
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        file = request.files['image']
        img = Image.open(file.stream).convert('RGB').resize((640, 640))
        
        temp_path = os.path.join(TEMP_DIR, 'temp_image.jpg')
        logging.debug(f"Saving image to: {temp_path}")
        img.save(temp_path, 'JPEG')
        
        if not os.path.exists(temp_path):
            raise FileNotFoundError(f"Image file not found at: {temp_path}")
        
        # Call Roboflow local workflow
        result = CLIENT.run_workflow(
            workspace_name="suryas-saturn",
            workflow_id="custom-workflow-3",
            images={"image": temp_path}
        )
        
        # Filter valid predictions
        filtered_result = []
        for item in result:
            if 'predictions' in item and 'predictions' in item['predictions']:
                valid_predictions = {
                    key: value for key, value in item['predictions']['predictions'].items()
                    if key in VALID_CLASSES
                }
                filtered_item = {
                    'predictions': {
                        'image': item['predictions']['image'],
                        'inference_id': item['predictions']['inference_id'],
                        'prediction_type': item['predictions']['prediction_type'],
                        'predictions': valid_predictions,
                        'time': item['predictions']['time']
                    }
                }
                # Find top valid class
                top_class = max(valid_predictions.items(), key=lambda x: x[1]['confidence'], default=None)
                filtered_item['top_class'] = top_class[0] if top_class else None
                filtered_item['top_confidence'] = top_class[1]['confidence'] if top_class else None
                filtered_result.append(filtered_item)
        
        if os.path.exists(temp_path):
            os.remove(temp_path)
            logging.debug(f"Deleted temporary file: {temp_path}")
        
        logging.debug(f"Filtered Roboflow result: {filtered_result}")
        return jsonify({'result': filtered_result})
    except Exception as e:
        logging.error(f"Error processing image: {str(e)}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
