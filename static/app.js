const sportSelect = document.getElementById("sport");
const sportMessage = document.getElementById("sport-message");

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
        updateSportMessage();
    } catch (error) {
        console.error(error);
        sportMessage.textContent = "Could not load sports. Please refresh.";
    }
}

loadSports();