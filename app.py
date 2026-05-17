import sys
import os
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from flask import Flask, jsonify, request, send_from_directory
from data_manager.record_manager import RecordManager
from models.car import Car
from models.race_car import RaceCar
from models.formula_car import FormulaCar

app = Flask(__name__, static_folder='static')
manager = RecordManager()
manager.load()


# ── SERVE HTML ────────────────────────────────────────
@app.route('/')
def index():
    return send_from_directory('static', 'index.html')


# ── GET ALL CARS ──────────────────────────────────────
@app.route('/api/cars', methods=['GET'])
def get_cars():
    cars = [c.to_dict() for c in manager.all_cars()]
    return jsonify(cars)


# ── ADD CAR ───────────────────────────────────────────
@app.route('/api/cars', methods=['POST'])
def add_car():
    data = request.get_json()
    try:
        car_type = data.get('type', 'Car')

        if car_type == 'FormulaCar':
            car = FormulaCar(
                data['brand'], data['model'],
                int(data['year']), float(data.get('mileage', 0)),
                float(data.get('top_speed', 0)),
                int(data.get('engine_cc', 0)),
                data.get('team', 'Independent'),
                data.get('formula_class', 'F1'),
                float(data.get('downforce_kg', 0)),
                int(data.get('championships', 0))
            )
        elif car_type == 'RaceCar':
            car = RaceCar(
                data['brand'], data['model'],
                int(data['year']), float(data.get('mileage', 0)),
                float(data.get('top_speed', 0)),
                int(data.get('engine_cc', 0)),
                data.get('team', 'Independent')
            )
        else:
            car = Car(
                data['brand'], data['model'],
                int(data['year']), float(data.get('mileage', 0))
            )

        manager.add_car(car)
        manager.save()
        return jsonify(car.to_dict()), 201

    except ValueError as e:
        return jsonify({'error': str(e)}), 400


# ── EDIT CAR ──────────────────────────────────────────
@app.route('/api/cars/<int:car_id>', methods=['PUT'])
def update_car(car_id):
    data = request.get_json()
    car = manager.get_car(car_id)
    if not car:
        return jsonify({'error': 'Car not found'}), 404

    try:
        # Удаляем старую и создаём новую с тем же id
        manager.remove_car(car_id)

        car_type = car.__class__.__name__

        if car_type == 'FormulaCar':
            new_car = FormulaCar(
                data.get('brand', car.brand),
                data.get('model', car.model),
                int(data.get('year', car.year)),
                float(data.get('mileage', car.mileage)),
                float(data.get('top_speed', 0)),
                int(data.get('engine_cc', 0)),
                data.get('team', 'Independent'),
                data.get('formula_class', 'F1'),
                float(data.get('downforce_kg', 0)),
                int(data.get('championships', 0))
            )
        elif car_type == 'RaceCar':
            new_car = RaceCar(
                data.get('brand', car.brand),
                data.get('model', car.model),
                int(data.get('year', car.year)),
                float(data.get('mileage', car.mileage)),
                float(data.get('top_speed', 0)),
                int(data.get('engine_cc', 0)),
                data.get('team', 'Independent')
            )
        else:
            new_car = Car(
                data.get('brand', car.brand),
                data.get('model', car.model),
                int(data.get('year', car.year)),
                float(data.get('mileage', car.mileage))
            )

        # Восстанавливаем оригинальный id
        new_car._id = car_id
        manager.add_car(new_car)
        manager.save()
        return jsonify(new_car.to_dict())

    except ValueError as e:
        return jsonify({'error': str(e)}), 400


# ── DELETE CAR ────────────────────────────────────────
@app.route('/api/cars/<int:car_id>', methods=['DELETE'])
def delete_car(car_id):
    removed = manager.remove_car(car_id)
    if not removed:
        return jsonify({'error': 'Car not found'}), 404
    manager.save()
    return jsonify({'message': f'Car #{car_id} deleted'}), 200


# ── STATS ─────────────────────────────────────────────
@app.route('/api/stats', methods=['GET'])
def get_stats():
    summary = manager.mileage_summary()
    top_speed_cars = manager.cars_sorted_by_speed()[:5]
    return jsonify({
        'mileage': summary,
        'top_speed': [c.to_dict() for c in top_speed_cars],
        'brands': list(manager.get_brands()),
        'total': len(manager.all_cars())
    })


if __name__ == '__main__':
    print("\n" + "═" * 45)
    print("  🏎  RACEVAULT SERVER STARTING...")
    print("  🌐  Open: http://127.0.0.1:5000")
    print("═" * 45 + "\n")
    app.run(debug=True, port=5000)