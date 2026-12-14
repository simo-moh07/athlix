const registerForm = document.getElementById("register-form");
const registerMessage = document.getElementById("register-message");
const registerButton = document.getElementById("register-button");

registerForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const fullName = document.getElementById("full-name").value.trim();
    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value;

    registerButton.disabled = true;
    registerMessage.textContent = "Creating your account...";

    const userData = {
        full_name: fullName,
        email: email,
        password: password
    };

    try {
        const response = await fetch("/api/auth/register", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(userData)
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Registration failed.");
        }

        registerMessage.textContent =
            "Account created successfully! Redirecting to login...";

        setTimeout(function () {
            window.location.href = "/login";
        }, 1500);

    } catch (error) {
        console.error(error);
        registerMessage.textContent = error.message;

    } finally {
        registerButton.disabled = false;
    }
});
