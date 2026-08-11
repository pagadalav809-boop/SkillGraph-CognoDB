from flask import Flask, jsonify, render_template

from db import connect_database, get_driver
from queries import (
    PEOPLE_QUERY,
    RECOMMEND_JOBS_QUERY,
    MISSING_SKILLS_QUERY
)


app = Flask(__name__)


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

@app.route("/")
def home():
    return render_template("index.html")


# --------------------------------------------------
# DATABASE HEALTH CHECK
# --------------------------------------------------

@app.route("/api/health")
def health():

    try:
        driver = get_driver()

        if driver is None:
            return jsonify({
                "status": "error",
                "database": "not connected"
            }), 503

        with driver.session() as session:

            result = session.run(
                "RETURN 1 AS status"
            )

            record = result.single()

            if record and record["status"] == 1:
                return jsonify({
                    "status": "ok",
                    "database": "connected"
                })

        return jsonify({
            "status": "error",
            "database": "not connected"
        }), 503

    except Exception as error:

        print("Health error:", error)

        return jsonify({
            "status": "error",
            "message": str(error)
        }), 503


# --------------------------------------------------
# GET ALL PEOPLE / CANDIDATES
# --------------------------------------------------

@app.route("/api/people")
def get_people():

    try:
        driver = get_driver()

        if driver is None:
            return jsonify({
                "error": "Database is not connected"
            }), 503

        with driver.session() as session:

            result = session.run(
                PEOPLE_QUERY
            )

            people = [
                record.data()
                for record in result
            ]

        return jsonify(people)

    except Exception as error:

        print("People error:", error)

        return jsonify({
            "error": str(error)
        }), 503


# --------------------------------------------------
# RECOMMENDED JOBS
# --------------------------------------------------

@app.route("/api/recommendations/<person_id>")
def recommendations(person_id):

    try:
        print("Recommendation request for:", person_id)

        driver = get_driver()

        if driver is None:
            return jsonify({
                "error": "Database is not connected"
            }), 503

        with driver.session() as session:

            result = session.run(
                RECOMMEND_JOBS_QUERY,
                person_id=person_id
            )

            jobs = [
                record.data()
                for record in result
            ]

        print("Recommended jobs:", jobs)

        return jsonify(jobs)

    except Exception as error:

        print("Recommendation error:", error)

        return jsonify({
            "error": str(error)
        }), 503


# --------------------------------------------------
# MISSING SKILLS
# --------------------------------------------------

@app.route("/api/jobs/<job_id>/missing-skills/<person_id>")
def missing_skills(job_id, person_id):

    try:
        driver = get_driver()

        if driver is None:
            return jsonify({
                "error": "Database is not connected"
            }), 503

        with driver.session() as session:

            result = session.run(
                MISSING_SKILLS_QUERY,
                person_id=person_id,
                job_id=job_id
            )

            skills = [
                record.data()
                for record in result
            ]

        return jsonify(skills)

    except Exception as error:

        print("Skill error:", error)

        return jsonify({
            "error": str(error)
        }), 503


# --------------------------------------------------
# 404 ERROR
# --------------------------------------------------

@app.errorhandler(404)
def page_not_found(error):

    return jsonify({
        "error": "Page not found"
    }), 404


# --------------------------------------------------
# 500 ERROR
# --------------------------------------------------

@app.errorhandler(500)
def internal_error(error):

    return jsonify({
        "error": "Internal server error"
    }), 500


# --------------------------------------------------
# START APPLICATION
# --------------------------------------------------

if __name__ == "__main__":

    try:

        connect_database()

        print("Starting SkillGraph application...")

        app.run(
            host="0.0.0.0",
            port=5000,
            debug=True
        )

    except Exception as error:

        print("Application startup error:", error)