from flask import Flask, jsonify, request
import pandas as pd

app = Flask(__name__)

df = pd.read_csv("../data/practice_data1.csv")


@app.route("/")
def home():
    return "Datacrew Flask API is running"


@app.route("/api/summary")
def summary():
    result = {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "column_names": list(df.columns)
    }
    return jsonify(result)

@app.route("/api/metrics")
def metrics():
    result = {
        "total_students": int(df.shape[0]),
        "average_exam_score": round(float(df["exam_score"].mean()), 2),
        "average_attendance": round(float(df["attendance"].mean()), 2),
        "average_study_hours": round(float(df["study_hours"].mean()), 2)
    }
    return jsonify(result)


@app.route("/api/placement-options")
def placement_options():
    result = list(df["placement_status"].unique())
    return jsonify(result)


@app.route("/api/placement-counts")
def placement_counts():
    result = df["placement_status"].value_counts().to_dict()
    return jsonify(result)


@app.route("/api/averages-by-placement")
def averages_by_placement():
    result = df.groupby("placement_status")[[
        "study_hours",
        "attendance",
        "exam_score"
    ]].mean().round(2).reset_index().to_dict(orient="records")

    return jsonify(result)


@app.route("/api/top-scorers")
def top_scorers():
    limit = request.args.get("limit", default=10, type=int)

    top_df = df.sort_values("exam_score", ascending=False).head(limit)

    result = top_df.to_dict(orient="records")
    return jsonify(result) 


@app.route("/api/filter-students")
def filter_students():
    placement_status = request.args.get("placement_status", default=None)
    min_score = request.args.get("min_score", default=0, type=float)

    filtered_df = df.copy()

    if placement_status:
        filtered_df = filtered_df[
            filtered_df["placement_status"] == placement_status
        ]

    filtered_df = filtered_df[
        filtered_df["exam_score"] >= min_score
    ]

    result = filtered_df.to_dict(orient="records")
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)