const personSelect = document.getElementById("personSelect");

const jobList = document.getElementById("jobList");

const loading = document.getElementById("loading");

const errorBox = document.getElementById("error");

const emptyBox = document.getElementById("empty");

const databaseStatus = document.getElementById("databaseStatus");


async function checkDatabase() {

    try {

        const response = await fetch("/api/health");

        const data = await response.json();

        if (response.ok) {

            databaseStatus.textContent = "Database Connected";

        } else {

            databaseStatus.textContent = "Database Error";
        }

    } catch (error) {

        databaseStatus.textContent = "Database Offline";
    }
}


async function loadPeople() {

    try {

        const response = await fetch("/api/people");

        const people = await response.json();

        if (!response.ok) {

            throw new Error(
                people.error || "Unable to load candidates"
            );
        }


        personSelect.innerHTML = `
            <option value="">
                Select a candidate
            </option>
        `;


        people.forEach(person => {

            const option = document.createElement("option");

            option.value = person.id;

            option.textContent =
                `${person.name} (${person.email})`;

            personSelect.appendChild(option);

        });

    } catch (error) {

        personSelect.innerHTML = `
            <option value="">
                Unable to load candidates
            </option>
        `;

        showError(error.message);
    }
}


async function loadRecommendations(personId) {

    jobList.innerHTML = "";

    errorBox.classList.add("hidden");

    emptyBox.classList.add("hidden");

    loading.classList.remove("hidden");


    try {

        const response = await fetch(
            `/api/recommendations/${personId}`
        );

        const jobs = await response.json();


        if (!response.ok) {

            throw new Error(
                jobs.error || "Unable to load jobs"
            );
        }


        loading.classList.add("hidden");


        if (jobs.length === 0) {

            emptyBox.classList.remove("hidden");

            return;
        }


        jobs.forEach(job => {

            const card = document.createElement("div");

            card.className = "job-card";


            card.innerHTML = `

                <div class="job-title">
                    ${job.job_title}
                </div>

                <div class="company">
                    ${job.company} · ${job.location}
                </div>

                <span class="badge">
                    ${job.level}
                </span>

                <br><br>

                <div class="match">
                    ${job.match_percentage}% skill match
                </div>

                <div class="progress">

                    <div
                        class="progress-bar"
                        style="width: ${job.match_percentage}%">
                    </div>

                </div>

                <p>
                    You match
                    ${job.matched_skills}
                    of
                    ${job.total_required}
                    required skills.
                </p>

            `;


            jobList.appendChild(card);

        });


    } catch (error) {

        loading.classList.add("hidden");

        showError(error.message);
    }
}


function showError(message) {

    errorBox.textContent = message;

    errorBox.classList.remove("hidden");
}


personSelect.addEventListener(
    "change",
    function () {

        const personId = this.value;

        if (!personId) {

            jobList.innerHTML = "";

            return;
        }

        loadRecommendations(personId);

    }
);


checkDatabase();

loadPeople();