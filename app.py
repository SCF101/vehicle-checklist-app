
from flask import Flask, render_template_string, request, redirect
import json
import os
from datetime import datetime

app = Flask(__name__)

FORM_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Vehicle Checklist</title>
</head>
<body>
    <h2>Daily Vehicle Checklist for Drivers</h2>
    <form method="POST">
        <h3>Driver Information</h3>
        Name: <input type="text" name="name"><br>
        Date: <input type="date" name="date"><br>
        Vehicle Registration Number: <input type="text" name="vehicle_reg"><br>
        Odometer Reading: <input type="number" name="odometer"><br>

        <h3>Exterior Checks</h3>
        {% for item in exterior %}
            <input type="checkbox" name="exterior" value="{{ item }}"> {{ item }}<br>
        {% endfor %}

        <h3>Interior Checks</h3>
        {% for item in interior %}
            <input type="checkbox" name="interior" value="{{ item }}"> {{ item }}<br>
        {% endfor %}

        <h3>Under the Hood</h3>
        {% for item in hood %}
            <input type="checkbox" name="hood" value="{{ item }}"> {{ item }}<br>
        {% endfor %}

        <h3>Safety Equipment</h3>
        {% for item in safety %}
            <input type="checkbox" name="safety" value="{{ item }}"> {{ item }}<br>
        {% endfor %}

        <h3>Additional Notes</h3>
        Issues Found: <textarea name="issues"></textarea><br>
        Action Taken: <textarea name="action"></textarea><br>
        Signature: <input type="text" name="signature"><br>

        <input type="submit" value="Submit">
    </form>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def checklist():
    if request.method == "POST":
        data = {
            "name": request.form.get("name"),
            "date": request.form.get("date"),
            "vehicle_reg": request.form.get("vehicle_reg"),
            "odometer": request.form.get("odometer"),
            "exterior": request.form.getlist("exterior"),
            "interior": request.form.getlist("interior"),
            "hood": request.form.getlist("hood"),
            "safety": request.form.getlist("safety"),
            "issues": request.form.get("issues"),
            "action": request.form.get("action"),
            "signature": request.form.get("signature")
        }

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"submissions/checklist_{timestamp}.json"
        os.makedirs("submissions", exist_ok=True)
        with open(filename, "w") as f:
            json.dump(data, f, indent=4)

        return redirect("/")

    return render_template_string(FORM_TEMPLATE,
        exterior=["Tyres", "Lights", "Mirrors", "Windshield & Windows", "Wipers & Washer Fluid", "Body Damage", "License Plates"],
        interior=["Seatbelts", "Dashboard Warning Lights", "Horn", "Air Conditioning / Heater", "Cleanliness"],
        hood=["Engine Oil Level", "Coolant Level", "Brake Fluid Level", "Battery Condition", "Belts & Hoses"],
        safety=["Fire Extinguisher", "First Aid Kit", "Emergency Triangle", "Spare Tyre & Jack"]
    )

if __name__ == "__main__":
    app.run(debug=True)
