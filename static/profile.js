// Require login before accessing an athlete profile
if (!localStorage.getItem("access_token")) {
    window.location.href = "/login";
}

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
        const response = await authFetch("/api/profiles/" + profileId);

        if (response.status === 404) {
            athleteDetails.textContent = "Athlete profile not found.";
            return;
        }

        if (!response.ok) {
            throw new Error("Could not load athlete profile");
        }

        const profile = await response.json();

        athleteDetails.innerHTML = "";

        // Create profile card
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

        // Create action buttons
        const actions = document.createElement("div");
        actions.className = "profile-actions";

        const editButton = document.createElement("button");
        editButton.textContent = "Edit Profile";
        editButton.type = "button";

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete Profile";
        deleteButton.type = "button";
        deleteButton.className = "delete-button";

        actions.append(editButton, deleteButton);

        card.append(title, level, days, id, actions);
        athleteDetails.appendChild(card);

        // Edit button
        editButton.addEventListener("click", function () {
            showEditForm(profile);
        });

        // Delete button
        deleteButton.addEventListener("click", deleteAthleteProfile);

    } catch (error) {
        console.error(error);
        athleteDetails.textContent =
            "Could not load athlete profile. Please try again.";
    }
}


// Display the edit form
function showEditForm(profile) {
    athleteDetails.innerHTML = "";

    const form = document.createElement("form");
    form.className = "edit-form";

    // Sport selection
    const sportLabel = document.createElement("label");
    sportLabel.textContent = "Sport";

    const sportSelect = document.createElement("select");
    sportSelect.required = true;

    const sports = ["Boxing", "Football", "Cycling"];

    for (const sport of sports) {
        const option = document.createElement("option");
        option.value = sport;
        option.textContent = sport;

        if (sport === profile.sport) {
            option.selected = true;
        }

        sportSelect.appendChild(option);
    }

    sportLabel.appendChild(sportSelect);

    // Experience level selection
    const levelLabel = document.createElement("label");
    levelLabel.textContent = "Experience level";

    const levelSelect = document.createElement("select");
    levelSelect.required = true;

    const levels = ["Beginner", "Intermediate", "Advanced"];

    for (const level of levels) {
        const option = document.createElement("option");
        option.value = level;
        option.textContent = level;

        if (level === profile.level) {
            option.selected = true;
        }

        levelSelect.appendChild(option);
    }

    levelLabel.appendChild(levelSelect);

    // Training days input
    const daysLabel = document.createElement("label");
    daysLabel.textContent = "Training days per week";

    const daysInput = document.createElement("input");
    daysInput.type = "number";
    daysInput.min = "1";
    daysInput.max = "7";
    daysInput.step = "1";
    daysInput.value = profile.training_days;
    daysInput.required = true;

    daysLabel.appendChild(daysInput);

    // Save button
    const saveButton = document.createElement("button");
    saveButton.type = "submit";
    saveButton.textContent = "Save Changes";

    // Cancel button
    const cancelButton = document.createElement("button");
    cancelButton.type = "button";
    cancelButton.textContent = "Cancel";
    cancelButton.className = "cancel-button";

    form.append(
        sportLabel,
        levelLabel,
        daysLabel,
        saveButton,
        cancelButton
    );

    athleteDetails.appendChild(form);

    // Save updated profile
    form.addEventListener("submit", async function (event) {
        event.preventDefault();

        const updatedProfile = {
            sport: sportSelect.value,
            level: levelSelect.value,
            training_days: Number(daysInput.value)
        };

        saveButton.disabled = true;
        saveButton.textContent = "Saving...";

        try {
            const response = await authFetch("/api/profiles/" + profileId, {
                method: "PUT",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(updatedProfile)
            });

            if (!response.ok) {
                throw new Error("Could not update profile");
            }

            alert("Profile updated successfully!");

            await loadAthleteProfile();

        } catch (error) {
            console.error(error);
            alert("Could not update profile. Please try again.");

            saveButton.disabled = false;
            saveButton.textContent = "Save Changes";
        }
    });

    // Cancel editing
    cancelButton.addEventListener("click", function () {
        loadAthleteProfile();
    });
}


// Delete athlete profile
async function deleteAthleteProfile() {
    const confirmed = confirm(
        "Are you sure you want to delete this athlete profile? This action cannot be undone."
    );

    if (!confirmed) {
        return;
    }

    try {
       const response = await authFetch("/api/profiles/" + profileId, {
        method: "DELETE"
        });

        if (!response.ok) {
            throw new Error("Could not delete profile");
        }

        alert("Profile deleted successfully!");

        window.location.href = "/";

    } catch (error) {
        console.error(error);
        alert("Could not delete profile. Please try again.");
    }
}


// Load profile when page opens
loadAthleteProfile();
