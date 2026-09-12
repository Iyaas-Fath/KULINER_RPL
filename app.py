from flask import Flask, render_template, jsonify, request, send_file
from pathlib import Path
import io
import json

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data.json"


def load_foods():
    """Read the local food dataset."""
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, list):
            raise ValueError("data.json harus berisi list.")
        return data
    except (OSError, json.JSONDecodeError, ValueError) as error:
        raise RuntimeError(f"Gagal membaca data.json: {error}")


def save_foods(data):
    """Save the food dataset locally as JSON."""
    temp_file = DATA_FILE.with_suffix(".tmp")
    with temp_file.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
    temp_file.replace(DATA_FILE)


@app.route("/")
def index():
    foods = load_foods()
    return render_template("index.html", foods=foods)


@app.route("/api/foods")
def get_foods():
    return jsonify(load_foods())


@app.route("/api/export")
def export_data():
    foods = load_foods()
    content = json.dumps(foods, ensure_ascii=False, indent=2).encode("utf-8")

    return send_file(
        io.BytesIO(content),
        mimetype="application/json",
        as_attachment=True,
        download_name="bedah-kuliner-data.json",
    )


@app.route("/api/import", methods=["POST"])
def import_data():
    uploaded_file = request.files.get("file")

    if not uploaded_file or not uploaded_file.filename:
        return jsonify({
            "success": False,
            "message": "Silakan pilih file JSON terlebih dahulu."
        }), 400

    if not uploaded_file.filename.lower().endswith(".json"):
        return jsonify({
            "success": False,
            "message": "File yang diimpor harus berformat JSON."
        }), 400

    try:
        data = json.load(uploaded_file.stream)

        if not isinstance(data, list):
            raise ValueError("Format data harus berupa array/list.")

        # Validasi dasar agar data aplikasi tetap aman digunakan.
        for item in data:
            if not isinstance(item, dict):
                raise ValueError("Setiap data makanan harus berupa object.")

            required_fields = ["id", "name", "region", "category"]
            missing = [field for field in required_fields if field not in item]
            if missing:
                raise ValueError(
                    "Data makanan tidak lengkap. Field yang hilang: "
                    + ", ".join(missing)
                )

        save_foods(data)

        return jsonify({
            "success": True,
            "message": f"Import berhasil. {len(data)} data makanan telah disimpan."
        })

    except (json.JSONDecodeError, ValueError, OSError) as error:
        return jsonify({
            "success": False,
            "message": f"Import gagal: {error}"
        }), 400


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
