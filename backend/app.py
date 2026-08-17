from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():

    return """
    <h1>Smart Hotel Reservation System</h1>

    <p>Welcome to the Smart Hotel Platform</p>

    <p>
        Room reservation and guest experience
        management system
    </p>

    <p>
        Backend API is running successfully.
    </p>
    """


@app.route("/rooms")
def rooms():

    rooms = [

        {
            "room_id": 101,
            "type": "Single",
            "price": 2000
        },

        {
            "room_id": 102,
            "type": "Double",
            "price": 3500
        },

        {
            "room_id": 103,
            "type": "Deluxe",
            "price": 5000
        }

    ]

    return jsonify(rooms)


@app.route("/booking")
def booking():

    return """
    <h1>Hotel Room Booking</h1>

    <p>
        Room booking feature is available.
    </p>

    <p>
        Booking service is running successfully.
    </p>
    """


@app.route("/health")
def health():

    return jsonify({
        "status": "healthy",
        "service": "Smart Hotel Backend"
    })


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000
    )