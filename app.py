from flask import Flask
import os
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def hello():
    
    container_id = os.uname()[1]
    Date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"Hello, World! from container Herber Villegas {Date} {container_id}"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)