from flask import Blueprint, request, jsonify
from app.models import UploadedFile
from app.utils.validators import allowed_file
from app.services.file_service import process_file, save_file
from app.services.analysis_service import calculate_statistics, clean_data
from app.services.plot_service import generate_plot

api = Blueprint("api", __name__)


@api.route("/upload", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return jsonify({"error": "No file provided"}), 400

    file = request.files["file"]

    if not allowed_file(file.filename):
        return jsonify({"error": "Unsupported file type"}), 415

    try:
        df, extension = process_file(file)
        uploaded_file = save_file(file.filename, extension, df)

        return jsonify({
            "message": "File uploaded successfully",
            "file_id": uploaded_file.id
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@api.route("/data/stats/<int:file_id>", methods=["GET"])
def get_stats(file_id):
    uploaded_file = UploadedFile.query.get_or_404(file_id)

    try:
        result = calculate_statistics(uploaded_file)
        return jsonify({
            "mean": result.mean,
            "median": result.median,
            "correlation": result.correlation
        })
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@api.route("/data/clean/<int:file_id>", methods=["GET"])
def clean(file_id):
    uploaded_file = UploadedFile.query.get_or_404(file_id)
    clean_data(uploaded_file)
    return jsonify({"message": "Data cleaned"})


@api.route("/data/plot/<int:file_id>", methods=["GET"])
def plot(file_id):
    plot_type = request.args.get("type", "hist")
    uploaded_file = UploadedFile.query.get_or_404(file_id)

    try:
        image = generate_plot(uploaded_file, plot_type)
        return jsonify({"plot": image})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
