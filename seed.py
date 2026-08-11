from db import connect_database, get_driver, close_database


# --------------------------------------------------
# PEOPLE
# --------------------------------------------------

people = [
    {
        "id": "P001",
        "name": "Venkatesh",
        "email": "venkatesh@example.com"
    },
    {
        "id": "P002",
        "name": "Rahul",
        "email": "rahul@example.com"
    },
    {
        "id": "P003",
        "name": "Priya",
        "email": "priya@example.com"
    }
]


# --------------------------------------------------
# SKILLS
# --------------------------------------------------

skills = [
    "Python",
    "Django",
    "Flask",
    "JavaScript",
    "React",
    "SQL",
    "MySQL",
    "HTML",
    "CSS",
    "Machine Learning",
    "Git",
    "REST API"
]


# --------------------------------------------------
# COMPANIES
# --------------------------------------------------

companies = [
    {
        "id": "C001",
        "name": "TechNova",
        "location": "Hyderabad"
    },
    {
        "id": "C002",
        "name": "DataWorks",
        "location": "Bangalore"
    },
    {
        "id": "C003",
        "name": "CloudByte",
        "location": "Chennai"
    }
]


# --------------------------------------------------
# JOBS
# --------------------------------------------------

jobs = [
    {
        "id": "J001",
        "title": "Python Developer",
        "level": "Entry Level",
        "company_id": "C001"
    },
    {
        "id": "J002",
        "title": "Django Developer",
        "level": "Entry Level",
        "company_id": "C001"
    },
    {
        "id": "J003",
        "title": "Frontend Developer",
        "level": "Entry Level",
        "company_id": "C002"
    },
    {
        "id": "J004",
        "title": "Data Analyst",
        "level": "Entry Level",
        "company_id": "C002"
    },
    {
        "id": "J005",
        "title": "Machine Learning Engineer",
        "level": "Entry Level",
        "company_id": "C003"
    }
]


# --------------------------------------------------
# PERSON -> SKILLS
# --------------------------------------------------

person_skills = {
    "P001": [
        "Python",
        "Django",
        "SQL",
        "MySQL",
        "HTML",
        "CSS",
        "Git",
        "REST API"
    ],

    "P002": [
        "Python",
        "Flask",
        "SQL",
        "Git",
        "REST API"
    ],

    "P003": [
        "JavaScript",
        "React",
        "HTML",
        "CSS",
        "Git"
    ]
}


# --------------------------------------------------
# JOB -> SKILLS
# --------------------------------------------------

job_skills = {
    "J001": [
        "Python",
        "SQL",
        "Git",
        "REST API"
    ],

    "J002": [
        "Python",
        "Django",
        "SQL",
        "Git",
        "REST API"
    ],

    "J003": [
        "JavaScript",
        "React",
        "HTML",
        "CSS",
        "Git"
    ],

    "J004": [
        "Python",
        "SQL",
        "MySQL"
    ],

    "J005": [
        "Python",
        "Machine Learning",
        "SQL"
    ]
}


# --------------------------------------------------
# SEED DATABASE
# --------------------------------------------------

def seed_database(tx):

    # ----------------------------------------------
    # Create People
    # ----------------------------------------------

    for person in people:

        result = tx.run(
            """
            MERGE (p:Person {id: $id})
            SET p.name = $name,
                p.email = $email
            """,
            id=person["id"],
            name=person["name"],
            email=person["email"]
        )

        result.consume()


    # ----------------------------------------------
    # Create Skills
    # ----------------------------------------------

    for skill_name in skills:

        result = tx.run(
            """
            MERGE (s:Skill {name: $name})
            """,
            name=skill_name
        )

        result.consume()


    # ----------------------------------------------
    # Create Companies
    # ----------------------------------------------

    for company in companies:

        result = tx.run(
            """
            MERGE (c:Company {id: $id})
            SET c.name = $name,
                c.location = $location
            """,
            id=company["id"],
            name=company["name"],
            location=company["location"]
        )

        result.consume()


    # ----------------------------------------------
    # Create Jobs
    # ----------------------------------------------

    for job in jobs:

        result = tx.run(
            """
            MERGE (j:Job {id: $id})
            SET j.title = $title,
                j.level = $level
            """,
            id=job["id"],
            title=job["title"],
            level=job["level"]
        )

        result.consume()


        # Job -> Company

        result = tx.run(
            """
            MATCH (j:Job {id: $job_id})
            MATCH (c:Company {id: $company_id})
            MERGE (j)-[:OFFERED_BY]->(c)
            """,
            job_id=job["id"],
            company_id=job["company_id"]
        )

        result.consume()


    # ----------------------------------------------
    # Person -> Skill
    # ----------------------------------------------

    for person_id, skill_list in person_skills.items():

        for skill_name in skill_list:

            result = tx.run(
                """
                MATCH (p:Person {id: $person_id})
                MATCH (s:Skill {name: $skill_name})
                MERGE (p)-[:HAS_SKILL]->(s)
                """,
                person_id=person_id,
                skill_name=skill_name
            )

            result.consume()


    # ----------------------------------------------
    # Job -> Skill
    # ----------------------------------------------

    for job_id, skill_list in job_skills.items():

        for skill_name in skill_list:

            result = tx.run(
                """
                MATCH (j:Job {id: $job_id})
                MATCH (s:Skill {name: $skill_name})
                MERGE (j)-[:REQUIRES]->(s)
                """,
                job_id=job_id,
                skill_name=skill_name
            )

            result.consume()

    return True


# --------------------------------------------------
# MAIN
# --------------------------------------------------

def main():

    try:

        print("Connecting to CognoDB...")

        connect_database()

        driver = get_driver()

        print("Starting seed process...")

        with driver.session() as session:

            session.execute_write(seed_database)

        print("Seed data inserted successfully!")

    except Exception as error:

        print("Seed error:", error)

    finally:

        close_database()


# --------------------------------------------------
# RUN PROGRAM
# --------------------------------------------------

if __name__ == "__main__":
    main()