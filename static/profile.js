
const athleteDetails = document.getElementById("athlete-details");

// Get the profile ID from the URL
const urlParams = new URLSearchParams(window.location.search);
const profileId = urlParams.get("id");

async function loadAthleteProfile() {
    if (!profileId || !/^\d+$/.test(profileId)) {
        athleteDetails.textContent = "Invalid athlete profile ID.";
        return;
    }

    try {
        const response = await fetch("/api/profiles/" + profileId);

        if (response.status === 404) {
            athleteDetails.textContent = "Athlete profile not found.";
            return;
        }

        if (!response.ok) {
            throw new Error("Could not load athlete profile");
        }

        const profile = await response.json();

        athleteDetails.innerHTML = "";

        const card = document.createElement("article");
        card.className = "profile-card";

        const title = document.createElement("h2");
        title.textContent = profile.sport;

        const level = document.createElement("p");
        level.textContent = "Experience level: " + profile.level;

        const days = document.createElement("p");
        days.textContent =
            "Training days per week: " + profile.training_days;

        const id = document.createElement("p");
        id.className = "profile-id";
        id.textContent = "Profile ID: " + profile.id;

        card.append(title, level, days, id);
        athleteDetails.appendChild(card);

    } catch (error) {
        console.error(error);
        athleteDetails.textContent =
            "Could not load athlete profile. Please try again.";
    }
}

loadAthleteProfile();
