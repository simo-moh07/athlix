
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

const trainingProgramsContainer =
    document.getElementById("training-programs-container");

const recommendationsContainer = document.getElementById(
    "recommendations-container"
);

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

// Load athlete training programs.
async function loadTrainingPrograms() {
    try {
        trainingProgramsContainer.textContent =
            "Loading your training programs...";

        const response = await authFetch("/api/training/");

        if (response.status === 401) {
            logout();
            return;
        }

        if (!response.ok) {
            throw new Error("Could not load training programs.");
        }

        const data = await response.json();
        const programs = data.programs || [];

        trainingProgramsContainer.replaceChildren();

        if (programs.length === 0) {
            const message = document.createElement("p");
            message.textContent =
                "You don't have any training programs yet.";

            trainingProgramsContainer.appendChild(message);
            return;
        }

        programs.forEach(program => {
            const card = document.createElement("div");
            card.className = "training-program-card";

            const title = document.createElement("h3");
            title.textContent = program.title;
            card.appendChild(title);

            if (program.description) {
                const description = document.createElement("p");
                description.textContent = program.description;
                card.appendChild(description);
            }

            const duration = document.createElement("p");
            duration.textContent =
                "Duration: " + program.duration_weeks + " weeks";
            card.appendChild(duration);

            const daysHeading = document.createElement("h4");
            daysHeading.textContent = "Workout Schedule";
            card.appendChild(daysHeading);

            (program.days || []).forEach(day => {
                const daySection = document.createElement("div");
                daySection.className = "training-day";

                const dayTitle = document.createElement("h4");
                dayTitle.textContent =
                    "Day " + day.day_number + ": " + day.title;
                daySection.appendChild(dayTitle);

                if (day.description) {
                    const dayDescription = document.createElement("p");
                    dayDescription.textContent = day.description;
                    daySection.appendChild(dayDescription);
                }

                const exerciseList = document.createElement("ul");

                (day.exercises || []).forEach(exercise => {
                    const item = document.createElement("li");

                    item.textContent =
                        exercise.exercise_name +
                        " — " +
                        exercise.sets + " sets × " +
                        exercise.repetitions +
                        " reps (Rest: " +
                        exercise.rest_seconds + " sec)";

                    exerciseList.appendChild(item);
                });

                daySection.appendChild(exerciseList);
                card.appendChild(daySection);
            });

            trainingProgramsContainer.appendChild(card);
        });

    } catch (error) {
        console.error("Training programs error:", error);

        trainingProgramsContainer.textContent =
            "Could not load your training programs. Please try again.";
    }
}

// Load personalized training recommendations
async function loadRecommendations() {
    if (!recommendationsContainer) return;

    try {
        const response = await authFetch("/api/recommendations/");

        if (response.status === 401) {
            logout();
            return;
        }

        if (response.status === 404) {
            recommendationsContainer.textContent =
                "Please create your athlete profile to receive training recommendations.";
            return;
        }

        if (!response.ok) {
            throw new Error("Failed to load recommendations.");
        }

        const data = await response.json();

        recommendationsContainer.replaceChildren();

        const summary = document.createElement("p");
        summary.textContent =
            `${data.sport} | ${data.level} | ${data.training_days} training days per week`;
        recommendationsContainer.appendChild(summary);

        const description = document.createElement("p");
        description.textContent = data.description;
        recommendationsContainer.appendChild(description);

       data.schedule.forEach(day => {

            const dayCard = document.createElement("div");

            const heading = document.createElement("h3");
            heading.textContent = `Day ${day.day_number}: ${day.title}`;
            dayCard.appendChild(heading);

            const focus = document.createElement("p");
            focus.textContent = `Focus: ${day.focus}`;
            dayCard.appendChild(focus);

            if (day.is_rest_day) {
                const description = document.createElement("p");
                description.textContent =
                    "Recovery and muscle repair. Take a break and let your body recover.";

                dayCard.appendChild(description);
            } else {
                const exerciseList = document.createElement("ul");

                day.exercises.forEach(exercise => {
                    const item = document.createElement("li");

                    item.textContent =
                        `${exercise.exercise_name} — ` +
                        `${exercise.sets} sets × ${exercise.repetitions} ` +
                        `(Rest: ${exercise.rest_seconds} seconds)`;

                    exerciseList.appendChild(item);
                });

                dayCard.appendChild(exerciseList);
            }

            recommendationsContainer.appendChild(dayCard);
        });

        const safetyNote = document.createElement("p");
        safetyNote.textContent = data.safety_note;
        recommendationsContainer.appendChild(safetyNote);

    } catch (error) {
        console.error("Recommendations error:", error);
        recommendationsContainer.textContent =
            "Unable to load recommendations. Please try again later.";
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


// =================================
// TRAINING PROGRAM CREATION
// =================================

const createProgramForm = document.getElementById("create-program-form");
const programDaysContainer = document.getElementById("program-days-container");
const addTrainingDayButton = document.getElementById("add-training-day");
const programFormMessage = document.getElementById("program-form-message");
const saveProgramButton = document.getElementById("save-program-button");

const originalDayTemplate = programDaysContainer.firstElementChild.cloneNode(true);

// Update day and exercise numbering.
function updateProgramFormNumbers() {
    const days = programDaysContainer.querySelectorAll(".program-day-form");

    days.forEach((day, dayIndex) => {
        day.querySelector("h4").textContent =
            "Training Day " + (dayIndex + 1);

        const exercises = day.querySelectorAll(".program-exercise-form");

        exercises.forEach((exercise, exerciseIndex) => {
            exercise.querySelector("h5").textContent =
                "Exercise " + (exerciseIndex + 1);
        });
    });
}

// Add another exercise to a training day.
programDaysContainer.addEventListener("click", function (event) {
    if (!event.target.classList.contains("add-exercise-button")) {
        return;
    }

    const day = event.target.closest(".program-day-form");
    const exercisesContainer =
        day.querySelector(".day-exercises-container");

    const newExercise = exercisesContainer.firstElementChild.cloneNode(true);

    newExercise.querySelectorAll("input").forEach(input => {
        input.value = "";
    });

    newExercise.querySelector(".exercise-sets").value = 3;
    newExercise.querySelector(".exercise-rest").value = 60;

    exercisesContainer.appendChild(newExercise);
    updateProgramFormNumbers();
});

// Add another training day.
addTrainingDayButton.addEventListener("click", function () {
    const currentDays =
        programDaysContainer.querySelectorAll(".program-day-form");

    if (currentDays.length >= 7) {
        programFormMessage.textContent =
            "A program can have a maximum of 7 training days.";
        return;
    }

    const newDay = originalDayTemplate.cloneNode(true);

    newDay.querySelectorAll("input").forEach(input => {
        input.value = "";
    });

    newDay.querySelector(".exercise-sets").value = 3;
    newDay.querySelector(".exercise-rest").value = 60;

    programDaysContainer.appendChild(newDay);

    programFormMessage.textContent = "";
    updateProgramFormNumbers();
});

// Submit the training program.
createProgramForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    programFormMessage.textContent = "";
    saveProgramButton.disabled = true;
    saveProgramButton.textContent = "Creating program...";

    try {
        const dayForms =
            programDaysContainer.querySelectorAll(".program-day-form");

        const days = Array.from(dayForms).map((day, dayIndex) => {
            const exerciseForms =
                day.querySelectorAll(".program-exercise-form");

            const exercises = Array.from(exerciseForms).map(
                (exercise, exerciseIndex) => ({
                    exercise_name:
                        exercise.querySelector(".exercise-name").value.trim(),

                    sets: Number(
                        exercise.querySelector(".exercise-sets").value
                    ),

                    repetitions:
                        exercise.querySelector(".exercise-repetitions").value.trim(),

                    rest_seconds: Number(
                        exercise.querySelector(".exercise-rest").value
                    ),

                    exercise_order: exerciseIndex + 1,

                    notes:
                        exercise.querySelector(".exercise-notes").value.trim() || null
                })
            );

            return {
                day_number: dayIndex + 1,

                title: day.querySelector(".day-title").value.trim(),

                description:
                    day.querySelector(".day-description").value.trim() || null,

                exercises: exercises
            };
        });

        const program = {
            title: document.getElementById("program-title").value.trim(),

            description:
                document.getElementById("program-description").value.trim() || null,

            duration_weeks: Number(
                document.getElementById("program-duration").value
            ),

            days: days
        };

        const response = await authFetch("/api/training/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(program)
        });

        if (response.status === 401) {
            logout();
            return;
        }

        const data = await response.json();

        if (!response.ok) {
            const errorMessage =
                typeof data.detail === "string"
                    ? data.detail
                    : "Please check your program details and try again.";

            throw new Error(errorMessage);
        }

        programFormMessage.textContent =
            "Training program created successfully!";

        createProgramForm.reset();

        programDaysContainer.replaceChildren(
            originalDayTemplate.cloneNode(true)
        );

        updateProgramFormNumbers();

        await loadTrainingPrograms();

    } catch (error) {
        console.error("Program creation error:", error);

        programFormMessage.textContent =
            error.message || "Could not create the training program.";

    } finally {
        saveProgramButton.disabled = false;
        saveProgramButton.textContent = "Create Training Program";
    }
});

// Logout button.
logoutButton.addEventListener("click", logout);

// Load dashboard, training programs, and recommendations independently.
loadDashboard();
loadTrainingPrograms();
loadRecommendations();

// ==============================
// WORKOUT PROGRESS TRACKING
// ==============================

// Set today's date as the default workout date.
const workoutDateInput = document.getElementById("workout-date");

if (workoutDateInput) {
    const today = new Date();
    const localDate = new Date(
        today.getTime() - today.getTimezoneOffset() * 60000
    ).toISOString().split("T")[0];

    workoutDateInput.value = new Date(Date.now() - new Date().getTimezoneOffset() * 60000).toISOString().split("T")[0];

    
}


async function loadWorkoutStatistics() {
    try {
        const response = await authFetch("/api/progress/statistics");

        if (response.status === 401) {
            logout();
            return;
        }

        if (!response.ok) {
            throw new Error("Could not load workout statistics.");
        }

        const stats = await response.json();

        document.getElementById("stat-total-workouts").textContent =
            stats.total_workouts;

        document.getElementById("stat-total-hours").textContent =
            stats.total_hours;

        document.getElementById("stat-average-week").textContent =
            stats.average_workouts_per_week;

        document.getElementById("stat-weekly-workouts").textContent =
            stats.workouts_this_week;

    } catch (error) {
        console.error("Statistics error:", error);
    }
}



// Load and display workout history.
async function loadWorkoutLogs() {
    const history = document.getElementById("workout-history-container");

    try {
        const response = await authFetch("/api/progress/");

        if (response.status === 401) {
            logout();
            return;
        }

        if (!response.ok) {
            throw new Error("Could not load workout history.");
        }

        const data = await response.json();

        await loadWorkoutStatistics();
        history.replaceChildren();

        if (data.logs.length === 0) {
            const message = document.createElement("p");
            message.textContent = "You haven't logged any workouts yet.";
            history.appendChild(message);
            return;
        }

        const heading = document.createElement("h3");
        heading.textContent = "Workout History";
        history.appendChild(heading);

        data.logs.forEach(workout => {
            const card = document.createElement("div");
            card.className = "training-card";

            const name = document.createElement("h4");
            name.textContent = workout.workout_name;

            const date = document.createElement("p");
            date.textContent = `Date: ${String(workout.workout_date).split("T")[0]}`;

            const duration = document.createElement("p");
            duration.textContent = `Duration: ${workout.duration_minutes} minutes`;

            card.append(name, date, duration);

            if (workout.notes) {
                const notes = document.createElement("p");
                notes.textContent = `Notes: ${workout.notes}`;
                card.appendChild(notes);
            }

            const actions = document.createElement("div");
            actions.className = "workout-actions";

            const editButton = document.createElement("button");
            editButton.type = "button";
            editButton.textContent = "Edit";
            editButton.className = "edit-profile-button";

            editButton.addEventListener("click", () => {
                showWorkoutEditForm(workout, card);
            });

            const deleteButton = document.createElement("button");
            deleteButton.type = "button";
            deleteButton.textContent = "Delete";
            deleteButton.className = "delete-button";

            deleteButton.addEventListener("click", async () => {
                if (!confirm("Are you sure you want to delete this workout?")) {
                    return;
                }

                try {
                    const deleteResponse = await authFetch(
                        `/api/progress/${workout.id}`,
                        { method: "DELETE" }
                    );

                    if (deleteResponse.status === 401) {
                        logout();
                        return;
                    }

                    if (!deleteResponse.ok) {
                        throw new Error("Could not delete workout.");
                    }

                    await loadWorkoutLogs();

                } catch (error) {
                    alert(error.message);
                }
            });

            actions.append(editButton, deleteButton);
            card.appendChild(actions);
            history.appendChild(card);
        });

    } catch (error) {
        console.error("Unable to load workout progress:", error);
        console.error(error);
    }
}


function showWorkoutEditForm(workout, card) {
    card.replaceChildren();

    const heading = document.createElement("h4");
    heading.textContent = "Edit Workout";

    const form = document.createElement("form");
    form.className = "edit-form";

    const nameInput = document.createElement("input");
    nameInput.type = "text";
    nameInput.value = workout.workout_name;
    nameInput.required = true;
    nameInput.maxLength = 150;
    nameInput.placeholder = "Workout name";

    const dateInput = document.createElement("input");
    dateInput.type = "date";
    dateInput.value = String(workout.workout_date).split("T")[0];
    dateInput.required = true;

    const durationInput = document.createElement("input");
    durationInput.type = "number";
    durationInput.min = "1";
    durationInput.max = "1440";
    durationInput.value = workout.duration_minutes;
    durationInput.required = true;

    const notesInput = document.createElement("textarea");
    notesInput.value = workout.notes || "";
    notesInput.placeholder = "Workout notes (optional)";

    const saveButton = document.createElement("button");
    saveButton.type = "submit";
    saveButton.textContent = "Save Changes";

    const cancelButton = document.createElement("button");
    cancelButton.type = "button";
    cancelButton.textContent = "Cancel";
    cancelButton.className = "cancel-button";

    cancelButton.addEventListener("click", () => {
        loadWorkoutLogs();
    });

    form.append(
        nameInput,
        dateInput,
        durationInput,
        notesInput,
        saveButton,
        cancelButton
    );

    form.addEventListener("submit", async (event) => {
        event.preventDefault();

        const updatedWorkout = {
            workout_name: nameInput.value.trim(),
            workout_date: dateInput.value,
            duration_minutes: Number(durationInput.value),
            notes: notesInput.value.trim() || null
        };

        try {
            saveButton.disabled = true;

            const response = await authFetch(
                `/api/progress/${workout.id}`,
                {
                    method: "PUT",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify(updatedWorkout)
                }
            );

            if (response.status === 401) {
                logout();
                return;
            }

            if (!response.ok) {
                throw new Error("Could not update workout.");
            }

            await loadWorkoutLogs();

        } catch (error) {
            alert(error.message);
            saveButton.disabled = false;
        }
    });

    card.append(heading, form);
}

// Save a completed workout.
const workoutForm = document.getElementById("workout-log-form");

if (workoutForm) {
    workoutForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const message = document.getElementById("workout-form-message");
        const saveButton = document.getElementById("save-workout-button");

        saveButton.disabled = true;
        message.textContent = "Saving workout...";

        const workout = {
            workout_name: document.getElementById("workout-name").value.trim(),
            workout_date: document.getElementById("workout-date").value,
            duration_minutes: Number(
                document.getElementById("workout-duration").value
            ),
            notes: document.getElementById("workout-notes").value.trim() || null
        };

        try {
            const response = await authFetch("/api/progress/", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(workout)
            });

            if (response.status === 401) {
                logout();
                return;
            }

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.detail || "Could not save workout.");
            }

            message.textContent = "Workout saved successfully!";
            workoutForm.reset();

            // Restore today's date after resetting the form.
            workoutDateInput.value = new Date(Date.now() - new Date().getTimezoneOffset() * 60000).toISOString().split("T")[0];

            await loadWorkoutLogs();

        } catch (error) {
            message.textContent = error.message;
        } finally {
            saveButton.disabled = false;
        }
    });
}


// Load workout history when the dashboard opens.
loadWorkoutLogs();