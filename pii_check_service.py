"""
A simple microservice that checks for PII in received text using 1 method:
1. /check endpoint: using simple regex
"""

from flask import Flask, request, jsonify
import logging
import re

# Initialize Flask app
app = Flask(__name__)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Define a dictionary of common PII regex patterns - when simple regex is used
PII_PATTERNS = {
    "EMAIL": r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
    "US_PHONE": r"\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}",
    "US_SSN": r"\b\d{3}-\d{2}-\d{4}\b",
    "CREDIT_CARD": r"\b(?:\d{4}[-\s]?){3}\d{4}\b"
}

# / endpoint to verify the service is running
@app.route('/')
def home():
    """
    Root endpoint to verify the service is running.
    Returns a simple message indicating the service is operational.
    """
    return "String PII Checker Service is running!", 200


# /check endpoint to process text - check if any PII is present
@app.route('/check', methods=['POST'])
def check_text():
    """
    POST endpoint that receives JSON data with a text field,
    checks text for PII using regular expressions, and returns action=ALLOW|BLOCK and reson if action=BLOCK.   
    """
    try:
        # Get JSON data from request
        data = request.get_json()
        # Validate that JSON data exists
        if data is None:
            logger.warning("Request received without JSON data")
            return jsonify({
                "error": "Invalid request: JSON data required"
            }), 400
        
        # Check for 'text' field in the JSON data
        if 'text' not in data:
            logger.warning("Request received without 'text' field")
            return jsonify({
                "error": "Invalid request: 'text' field is required"
            }), 400
        
        # Get the text value
        text = data['text']
        
        # Validate that text is a string
        if not isinstance(text, str):
            logger.warning(f"Invalid text type received: {type(text)}")
            return jsonify({
                "error": "Invalid request: 'text' must be a string"
            }), 400
        
        logger.info(f"Successfully processed text: {text[:50]}...")
        
        # Check if PII is present in the text
        """
        Checks the input text for PII data using regex patterns.
        If detected, returns action="BLOCK" and the list of detected PII types.
        If no PII is detected, returns action="ALLOW".
        """
        action: str = "ALLOW"
        detected_pii = []

        # Loop through each PII type and its matching regex pattern
        for pii_type, pattern in PII_PATTERNS.items():
            # finditer() retrieves both the matched text and its exact index position
            matches = re.finditer(pattern, text)
    
            for match in matches:
               detected_pii.append({
                    "type": pii_type
                })
        # If PII is detected, return a block action with reason
        if detected_pii:
            action = "BLOCK"

        results = {
            "action": action,
            "reason": detected_pii
        }
        return (results), 200
        
    except Exception as e:
        # Handle any unexpected errors
        logger.error(f"Unexpected error: {str(e)}")
        return jsonify({
            "error": "Internal server error"
        }), 500

@app.route('/health', methods=['GET'])
def health_check():
    """
    Health check endpoint to verify the service is running.
    """
    return jsonify({
        "status": "healthy",
        "service": "check-microservice"
    }), 200

if __name__ == '__main__':
    # Run the Flask development server
    logger.info("Starting PII checker microservice on port 5001...")
    app.run(host='0.0.0.0', port=5001, debug=False)
