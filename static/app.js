// Require login before accessing the dashboard
if (!localStorage.getItem("access_token")) {
    window.location.href = "/login";
}
const sportSelect = document.getElementById("sport");
const sportMessage = document.getElementById("sport-message");
const profileForm = document.getElementById("profile-form");
const levelSelect = document.getElementById("level");
const trainingDaysInput = document.getElementById("training-days");
const saveButton = document.getElementById("save-button");
const profileMessage = document.getElementById("profile-message");
const profilesContainer = document.getElementById("profiles-container");
// Add logout button to the dashboard
const logoutButton = document.createElement("button");
logoutButton.textContent = "Logout";
logoutButton.id = "logout-button";

logoutButton.addEventListener("click", function () {
    localStorage.removeItem("access_token");
    window.location.href = "/login";
});

document.body.prepend(logoutButton);


// Send authenticated requests to the API
async function dashboardFetch(url, options = {}) {
    const token = localStorage.getItem("access_token");

    const headers = {
        ...options.headers
    };

    if (token) {
        headers.Authorization = `Bearer ${token}`;
    }

    return fetch(url, {
        ...options,
        headers
    });
}

// Update the selected sport message
function updateSportMessage() {
    if (sportSelect.value === "") {
        sportMessage.textContent = "Choose a sport to begin.";
    } else {
        sportMessage.textContent =
            "Selected sport: " + sportSelect.value + ".";
    }
}

sportSelect.addEventListener("change", updateSportMessage);

// Load available sports from FastAPI
async function loadSports() {
    sportSelect.disabled = true;
    saveButton.disabled = true;
    sportMessage.textContent = "Loading sports...";

    try {
        const response = await fetch("/api/sports");

        if (!response.ok) {
            throw new Error("Sports request failed");
        }

        const data = await response.json();

        for (const sport of data.sports) {
            const option = document.createElement("option");
            option.value = sport;
            option.textContent = sport;
            sportSelect.appendChild(option);
        }

        sportSelect.disabled = false;
        saveButton.disabled = false;
        updateSportMessage();

    } catch (error) {
        console.error(error);
        sportMessage.textContent =
            "Could not load sports. Please refresh.";
    }
}

// Load saved athlete profiles from FastAPI
async function loadProfiles() {
    profilesContainer.textContent = "Loading athlete profiles...";

    try {
        const response = await dashboardFetch("/api/profiles");

        if (!response.ok) {
            throw new Error("Could not load profiles");
        }

        const profiles = await response.json();

        profilesContainer.innerHTML = "";

        if (profiles.length === 0) {
            const message = document.createElement("p");
            message.className = "empty-message";
            message.textContent =
                "No athlete profiles yet. Create your first profile above.";

            profilesContainer.appendChild(message);
            return;
        }

        
for (const profile of profiles) {
    const link = document.createElement("a");
    link.className = "profile-card-link";
    link.href = "/profile?id=" + profile.id;

    const card = document.createElement("article");
    card.className = "profile-card";

    const title = document.createElement("h3");
    title.textContent = profile.sport;

    const level = document.createElement("p");
    level.textContent = "Experience: " + profile.level;

    const days = document.createElement("p");
    days.textContent =
        "Training days per week: " + profile.training_days;

    const id = document.createElement("p");
    id.className = "profile-id";
    id.textContent = "Profile ID: " + profile.id;

    card.append(title, level, days, id);
    link.appendChild(card);
    profilesContainer.appendChild(link);
}


    } catch (error) {
        console.error(error);
        profilesContainer.textContent =
            "Could not load athlete profiles. Please refresh.";
    }
}

// Save athlete profile to MySQL through FastAPI
async function saveProfile(event) {
    event.preventDefault();

    const profile = {
        sport: sportSelect.value,
        level: levelSelect.value,
        training_days: Number(trainingDaysInput.value)
    };

    saveButton.disabled = true;
    profileMessage.textContent = "Saving your profile...";

    try {
        const response = await dashboardFetch("/api/profiles", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(profile)
        });

        if (response.status === 422) {
            profileMessage.textContent =
                "Choose a sport, an experience level, and 1 to 7 training days.";
            return;
        }

        if (!response.ok) {
            throw new Error("Profile save failed");
        }

        const data = await response.json();

        profileMessage.textContent =
            "Profile saved successfully! Your profile ID is " +
            data.id + ".";

        // Refresh dashboard after saving
        await loadProfiles();

    } catch (error) {
        console.error(error);
        profileMessage.textContent =
            "Could not save your profile. Please try again.";

    } finally {
        saveButton.disabled = false;
    }
}

profileForm.addEventListener("submit", saveProfile);

// Start loading data
loadSports();
loadProfiles();

