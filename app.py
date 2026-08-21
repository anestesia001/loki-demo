import logging
import random
import time
from flask import Flask, jsonify

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)

@app.route('/')
def index():
    logger.info("Request to / endpoint")
    return jsonify({"status": "ok", "message": "Hello from Loki demo!"})

@app.route('/error')
def error():
    if random.random() < 0.5:
        logger.error("Random error occurred!")
        return jsonify({"status": "error"}), 500
    logger.warning("Warning: something might go wrong")
    return jsonify({"status": "warning"})

@app.route('/logs')
def logs():
    for i in range(5):
        logger.info(f"Log entry number {i+1}")
        time.sleep(0.5)
    return jsonify({"status": "ok", "message": "Generated 5 log entries"})

if __name__ == '__main__':
    logger.info("Starting application...")
    app.run(host='0.0.0.0', port=5000)
