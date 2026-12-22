
// Check whether the user is logged in.
if (!isLoggedIn()) {
    window.location.href = "/login";
}

// Get the dashboard elements.
const welcomeMessage = document.getElementById("welcome-message");
const athleteDetails = document.getElementById("athlete-details");
const logoutButton = document.getElementById("logout-button");

const completionPercentage = document.getElementById("completion-percentage");
const completionProgress = document.getElementById("completion-progress");
const completionMessage = document.getElementById("completion-message");

// Update the profile completion indicator.
function updateProfileCompletion(user, profile) {
    const fields = [
        user.full_name,
        user.email,
        profile?.sport,
        profile?.level,
        profile?.training_days
    ];

    const completedFields = fields.filter(
        value => value !== null &&
                 value !== undefined &&
                 String(value).trim() !== ""
    ).length;

    const percentage = (completedFields / fields.length) * 100;

    completionPercentage.textContent = percentage + "%";
    completionProgress.style.width = percentage + "%";

    if (percentage === 100) {
        completionMessage.textContent =
            "Your athlete profile is complete. Great work!";
    } else {
        completionMessage.textContent =
            "Complete your athlete profile to get the most out of ATHLIX.";
    }
}

// Load the dashboard information.
async function loadDashboard() {
    try {
        // Get the logged-in user's information.
        const userResponse = await authFetch("/api/auth/me");

        if (userResponse.status === 401) {
            logout();
            return;
        }

        if (!userResponse.ok) {
            throw new Error("Could not load user information.");
        }

        const user = await userResponse.json();

        welcomeMessage.textContent = "Welcome, " + user.full_name + "!";

        // Get the athlete's profile.
        const profileResponse = await authFetch("/api/profiles");

        if (profileResponse.status === 401) {
            logout();
            return;
        }

        if (!profileResponse.ok) {
            throw new Error("Could not load athlete profile.");
        }

        const profiles = await profileResponse.json();

        // Check whether the athlete has created a profile.
        if (profiles.length === 0) {
            athleteDetails.textContent =
                "You haven't created your athlete profile yet.";

            updateProfileCompletion(user, null);
            return;
        }

        const profile = profiles[0];

        // Display athlete information safely.
        athleteDetails.replaceChildren();

        const details = [
            ["Name", user.full_name],
            ["Email", user.email],
            ["Sport", profile.sport],
            ["Experience level", profile.level],
            ["Training days per week", profile.training_days]
        ];

        details.forEach(([label, value]) => {
            const paragraph = document.createElement("p");
            const strong = document.createElement("strong");

            strong.textContent = label + ": ";
            paragraph.appendChild(strong);
            paragraph.appendChild(document.createTextNode(String(value)));

            athleteDetails.appendChild(paragraph);
        });

        // Update profile completion.
        updateProfileCompletion(user, profile);

    } catch (error) {
        console.error(error);

        athleteDetails.textContent =
            "Could not load your dashboard. Please try again.";

        completionMessage.textContent =
            "Could not calculate profile completion.";
    }
}

// Logout button.
logoutButton.addEventListener("click", logout);

// Load dashboard when the page opens.
loadDashboard();
