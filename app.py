from flask import Flask, request, jsonify
from flask_cors import CORS
import pymysql

app = Flask(__name__)
CORS(app)

# DATABASE CONNECTION
db = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="car_chatbot"
)

# -----------------------------
# HOME ROUTE
# -----------------------------
@app.route('/')
def home():
    return "Car Chatbot Server Running"

# -----------------------------
# SAVE CAR DATA FROM ADMIN FORM
# -----------------------------
@app.route('/add_car', methods=['POST'])
def add_car():

    data = request.json

    car_name = data['car_name']
    brand = data['brand']
    model = data['model']
    price = data['price']
    fuel_type = data['fuel_type']
    color = data['color']

    cursor = db.cursor()

    sql = """
    INSERT INTO cars
    (car_name, brand, model, price, fuel_type, color)
    VALUES (%s,%s,%s,%s,%s,%s)
    """

    values = (
        car_name,
        brand,
        model,
        price,
        fuel_type,
        color
    )

    cursor.execute(sql, values)
    db.commit()

    return jsonify({
        "message": "Car Added Successfully"
    })

# -----------------------------
# CHATBOT ROUTE
# -----------------------------
@app.route('/chat', methods=['POST'])
def chat():

    user_message = request.json['message'].lower()

    cursor = db.cursor(pymysql.cursors.DictCursor)

    # GET ALL DATA LIVE
    cursor.execute("SELECT * FROM cars")
    cars = cursor.fetchall()

    response = "No data found."

    for car in cars:

        if car['car_name'].lower() in user_message:
            response = f"""
Car Name: {car['car_name']}
Brand: {car['brand']}
Model: {car['model']}
Price: {car['price']}
Fuel Type: {car['fuel_type']}
Color: {car['color']}
"""
            break

        elif car['brand'].lower() in user_message:
            response += f"""

Car Name: {car['car_name']}
Model: {car['model']}
Price: {car['price']}
Fuel: {car['fuel_type']}
"""

    return jsonify({
        "reply": response
    })

# -----------------------------
# RUN SERVER
# -----------------------------
if __name__ == '__main__':
    app.run(debug=True)