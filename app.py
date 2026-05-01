# Import Flask framework to create a simple web server
from flask import Flask

# Create Flask application instance
app = Flask(__name__)

# Define route for root URL "/"
@app.route("/")
def home():
    # This message will be shown in browser
    return "This message confirms execution inside Docker and Jenkins"

# Run the application
if __name__ == "__main__":
    # host="0.0.0.0" makes it accessible outside container
    # port=5000 is the internal app port
    app.run(host="0.0.0.0", port=5000)
