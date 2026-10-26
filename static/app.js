const sportSelect = document.getElementById("sport");
const sportMessage = document.getElementById("sport-message");
const profileForm = document.getElementById("profile-form");
const levelSelect = document.getElementById("level");
const trainingDaysInput = document.getElementById("training-days");
const previewButton = document.getElementById("preview-button");
const profileMessage = document.getElementById("profile-message");

function updateSportMessage() {
    if (sportSelect.value === "") {
        sportMessage.textContent = "Choose a sport to begin.";
    } else {
        sportMessage.textContent = "Selected sport: " + sportSelect.value + ".";
    }
}

sportSelect.addEventListener("change", updateSportMessage);
updateSportMessage();

async function loadSports() {
    sportSelect.disabled = true;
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
        previewButton.disabled = false;
        updateSportMessage();
    } catch (error) {
        console.error(error);
        sportMessage.textContent = "Could not load sports. Please refresh.";
    }
}

loadSports();

async function previewProfile(event) {
    event.preventDefault();

    const profile = {
        sport: sportSelect.value,
        level: levelSelect.value,
        training_days: Number(trainingDaysInput.value)
    };

    previewButton.disabled = true;
    profileMessage.textContent = "Checking your profile...";

    try {
        const response = await fetch("/api/profile/preview", {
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
            throw new Error("Profile request failed");
        }

        const data = await response.json();

        profileMessage.textContent =
            "Profile preview: " + data.sport +
            ", " + data.level +
            ". Available training days per week: " + data.training_days + ".";
    } catch (error) {
        console.error(error);
        profileMessage.textContent =
            "Could not preview your profile. Please try again.";
    } finally {
        previewButton.disabled = false;
    }
}

profileForm.addEventListener("submit", previewProfile);