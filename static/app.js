
const sportSelect = document.getElementById("sport");
const sportMessage = document.getElementById("sport-message");
const profileForm = document.getElementById("profile-form");
const levelSelect = document.getElementById("level");
const trainingDaysInput = document.getElementById("training-days");
const saveButton = document.getElementById("save-button");
const profileMessage = document.getElementById("profile-message");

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
        const response = await fetch("/api/profiles", {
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

    } catch (error) {
        console.error(error);
        profileMessage.textContent =
            "Could not save your profile. Please try again.";

    } finally {
        saveButton.disabled = false;
    }
}

profileForm.addEventListener("submit", saveProfile);

// Start loading sports
loadSports();
