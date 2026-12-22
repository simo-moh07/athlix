
// Require login.
if (!isLoggedIn()) {
    window.location.href = "/login";
}

const athleteDetails = document.getElementById("athlete-details");

// Load the athlete's profile.
async function loadAthleteProfile() {
    try {
        const response = await authFetch("/api/profiles");

        if (response.status === 401) {
            logout();
            return;
        }

        if (!response.ok) {
            throw new Error("Could not load athlete profile.");
        }

        const profiles = await response.json();

        // No profile exists: show the creation form.
        if (profiles.length === 0) {
            showCreateForm();
            return;
        }

        // A profile exists: display it.
        displayProfile(profiles[0]);

    } catch (error) {
        console.error(error);
        athleteDetails.textContent =
            "Could not load your profile. Please try again.";
    }
}

// Create a new athlete profile.
function showCreateForm() {
    athleteDetails.replaceChildren();

    const heading = document.createElement("h2");
    heading.textContent = "Create Your Athlete Profile";

    const form = document.createElement("form");
    form.className = "edit-form";

    // Sport selection.
    const sportLabel = document.createElement("label");
    sportLabel.textContent = "Sport";

    const sportSelect = document.createElement("select");
    sportSelect.required = true;

    ["Boxing", "Football", "Cycling"].forEach(sport => {
        const option = document.createElement("option");
        option.value = sport;
        option.textContent = sport;
        sportSelect.appendChild(option);
    });

    sportLabel.appendChild(sportSelect);

    // Experience level.
    const levelLabel = document.createElement("label");
    levelLabel.textContent = "Experience level";

    const levelSelect = document.createElement("select");
    levelSelect.required = true;

    ["Beginner", "Intermediate", "Advanced"].forEach(level => {
        const option = document.createElement("option");
        option.value = level;
        option.textContent = level;
        levelSelect.appendChild(option);
    });

    levelLabel.appendChild(levelSelect);

    // Training days.
    const daysLabel = document.createElement("label");
    daysLabel.textContent = "Training days per week";

    const daysInput = document.createElement("input");
    daysInput.type = "number";
    daysInput.min = "1";
    daysInput.max = "7";
    daysInput.value = "3";
    daysInput.required = true;

    daysLabel.appendChild(daysInput);

    // Submit button.
    const submitButton = document.createElement("button");
    submitButton.type = "submit";
    submitButton.textContent = "Create Profile";

    form.append(
        sportLabel,
        levelLabel,
        daysLabel,
        submitButton
    );

    athleteDetails.append(heading, form);

    form.addEventListener("submit", async function (event) {
        event.preventDefault();

        const profileData = {
            sport: sportSelect.value,
            level: levelSelect.value,
            training_days: Number(daysInput.value)
        };

        submitButton.disabled = true;
        submitButton.textContent = "Creating...";

        try {
            const response = await authFetch("/api/profiles", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(profileData)
            });

            if (response.status === 401) {
                logout();
                return;
            }

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(
                    errorData.detail || "Could not create profile."
                );
            }

            alert("Athlete profile created successfully!");

            await loadAthleteProfile();

        } catch (error) {
            console.error(error);
            alert(error.message);

            submitButton.disabled = false;
            submitButton.textContent = "Create Profile";
        }
    });
}

// Display an existing profile.
function displayProfile(profile) {
    athleteDetails.replaceChildren();

    const heading = document.createElement("h2");
    heading.textContent = profile.sport;

    const level = document.createElement("p");
    level.textContent = "Experience level: " + profile.level;

    const days = document.createElement("p");
    days.textContent =
        "Training days per week: " + profile.training_days;

    const editButton = document.createElement("button");
    editButton.textContent = "Edit Profile";
    editButton.type = "button";

    const deleteButton = document.createElement("button");
    deleteButton.textContent = "Delete Profile";
    deleteButton.type = "button";
    deleteButton.className = "delete-button";

    athleteDetails.append(
        heading,
        level,
        days,
        editButton,
        deleteButton
    );

    editButton.addEventListener("click", () => {
        showEditForm(profile);
    });

    deleteButton.addEventListener("click", () => {
        deleteAthleteProfile(profile.id);
    });
}

// Edit an existing profile.
function showEditForm(profile) {
    athleteDetails.replaceChildren();

    const heading = document.createElement("h2");
    heading.textContent = "Edit Athlete Profile";

    const form = document.createElement("form");

    const sportSelect = document.createElement("select");
    ["Boxing", "Football", "Cycling"].forEach(sport => {
        const option = document.createElement("option");
        option.value = sport;
        option.textContent = sport;
        option.selected = sport === profile.sport;
        sportSelect.appendChild(option);
    });

    const levelSelect = document.createElement("select");
    ["Beginner", "Intermediate", "Advanced"].forEach(level => {
        const option = document.createElement("option");
        option.value = level;
        option.textContent = level;
        option.selected = level === profile.level;
        levelSelect.appendChild(option);
    });

    const daysInput = document.createElement("input");
    daysInput.type = "number";
    daysInput.min = "1";
    daysInput.max = "7";
    daysInput.value = profile.training_days;
    daysInput.required = true;

    const saveButton = document.createElement("button");
    saveButton.type = "submit";
    saveButton.textContent = "Save Changes";

    const cancelButton = document.createElement("button");
    cancelButton.type = "button";
    cancelButton.textContent = "Cancel";

    form.append(
        sportSelect,
        levelSelect,
        daysInput,
        saveButton,
        cancelButton
    );

    athleteDetails.append(heading, form);

    form.addEventListener("submit", async function (event) {
        event.preventDefault();

        saveButton.disabled = true;

        try {
            const response = await authFetch(
                "/api/profiles/" + profile.id,
                {
                    method: "PUT",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        sport: sportSelect.value,
                        level: levelSelect.value,
                        training_days: Number(daysInput.value)
                    })
                }
            );

            if (response.status === 401) {
                logout();
                return;
            }

            if (!response.ok) {
                throw new Error("Could not update profile.");
            }

            alert("Profile updated successfully!");
            await loadAthleteProfile();

        } catch (error) {
            console.error(error);
            alert(error.message);
            saveButton.disabled = false;
        }
    });

    cancelButton.addEventListener("click", () => {
        displayProfile(profile);
    });
}

// Delete an existing profile.
async function deleteAthleteProfile(profileId) {
    if (!confirm("Are you sure you want to delete your athlete profile?")) {
        return;
    }

    try {
        const response = await authFetch(
            "/api/profiles/" + profileId,
            { method: "DELETE" }
        );

        if (response.status === 401) {
            logout();
            return;
        }

        if (!response.ok) {
            throw new Error("Could not delete profile.");
        }

        alert("Profile deleted successfully!");
        await loadAthleteProfile();

    } catch (error) {
        console.error(error);
        alert(error.message);
    }
}

// Load the page.
loadAthleteProfile();
