# --------------------------------------------------
# GET ALL PEOPLE
# --------------------------------------------------

PEOPLE_QUERY = """
MATCH (p:Person)
RETURN
    p.id AS id,
    p.name AS name,
    p.email AS email
ORDER BY p.name
"""


# --------------------------------------------------
# RECOMMEND JOBS
# --------------------------------------------------

RECOMMEND_JOBS_QUERY = """
MATCH (p:Person {id: $person_id})
      -[:HAS_SKILL]->(s:Skill)
      <-[:REQUIRES]-(j:Job)
      -[:OFFERED_BY]->(c:Company)

WITH
    p,
    j,
    c,
    COUNT(DISTINCT s) AS matched_skills

MATCH (j)-[:REQUIRES]->(required:Skill)

WITH
    p,
    j,
    c,
    matched_skills,
    COUNT(DISTINCT required) AS total_required

RETURN
    j.id AS job_id,
    j.title AS job_title,
    j.level AS level,
    c.name AS company,
    c.location AS location,
    matched_skills,
    total_required,
   ROUND(
    100.0 * matched_skills / total_required
) AS match_percentage
ORDER BY
    match_percentage DESC,
    matched_skills DESC
"""


# --------------------------------------------------
# MISSING SKILLS
# --------------------------------------------------

MISSING_SKILLS_QUERY = """
MATCH (p:Person {id: $person_id})
MATCH (j:Job {id: $job_id})

OPTIONAL MATCH (j)-[:REQUIRES]->(required:Skill)

OPTIONAL MATCH (p)-[:HAS_SKILL]->(candidate:Skill)
WHERE candidate.name = required.name

WITH
    j,
    required,
    candidate

RETURN
    j.title AS job_title,
    required.name AS required_skill,
    CASE
        WHEN candidate IS NULL THEN true
        ELSE false
    END AS missing

ORDER BY
    missing DESC,
    required_skill
"""