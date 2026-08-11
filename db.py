import os

from dotenv import load_dotenv
from neo4j import GraphDatabase

# Load variables from .env file
load_dotenv()

# Read connection details from environment variables
COGNODB_URI = os.getenv("COGNODB_URI")
COGNODB_USERNAME = os.getenv("COGNODB_USERNAME", "cognodb")
COGNODB_PASSWORD = os.getenv("COGNODB_PASSWORD")

driver = None


def connect_database():
    global driver

    if not COGNODB_URI:
        raise ValueError("COGNODB_URI is missing")

    if not COGNODB_PASSWORD:
        raise ValueError("COGNODB_PASSWORD is missing")

    driver = GraphDatabase.driver(
        COGNODB_URI,
        auth=(COGNODB_USERNAME, COGNODB_PASSWORD)
    )

    # Check the database connection
    driver.verify_connectivity()

    print("Connected to CognoDB successfully")


def get_driver():
    return driver


def close_database():
    global driver

    if driver:
        driver.close()
        driver = None

        print("CognoDB connection closed")