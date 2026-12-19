
const loginForm = document.getElementById("loginForm");

const registerForm = document.getElementById("registerForm");


// Display success or error messages

function showMessage(text, type) {

    const message = document.getElementById("message");

    message.textContent = text;

    message.className = `message ${type}`;
}


// Handle FastAPI error responses

function getErrorMessage(data) {

    if (Array.isArray(data.detail)) {

        return data.detail
            .map(error => error.msg)
            .join(", ");
    }

    return typeof data.detail === "string"
        ? data.detail
        : "Something went wrong.";
}


// ==============================
// LOGIN
// ==============================

if (loginForm) {

    loginForm.addEventListener("submit", async function(event) {

        event.preventDefault();

        const email = document.getElementById("email").value.trim();

        const password = document.getElementById("password").value;

        const button = loginForm.querySelector("button");

        button.disabled = true;
        button.textContent = "Signing in...";

        const formData = new URLSearchParams();

        formData.append("username", email);
        formData.append("password", password);

        try {

            const response = await fetch("/auth/login", {

                method: "POST",

                headers: {
                    "Content-Type":
                        "application/x-www-form-urlencoded"
                },

                body: formData
            });

            const data = await response.json();

            if (!response.ok) {

                showMessage(getErrorMessage(data), "error");

                return;
            }

            sessionStorage.setItem(
                "access_token",
                data.access_token
            );

            window.location.href = "/dashboard";

        } catch (error) {

            showMessage(
                "Unable to complete login. Please try again.",
                "error"
            );

        } finally {

            button.disabled = false;
            button.textContent = "Sign in";
        }

    });

}


// ==============================
// REGISTRATION
// ==============================

if (registerForm) {

    registerForm.addEventListener("submit", async function(event) {

        event.preventDefault();

        const name = document.getElementById("name").value.trim();

        const email = document.getElementById("email").value.trim();

        const password = document.getElementById("password").value;

        const confirmPassword =
            document.getElementById("confirmPassword").value;

        if (password !== confirmPassword) {

            showMessage("Passwords do not match.", "error");

            return;
        }

        const button = registerForm.querySelector("button");

        button.disabled = true;
        button.textContent = "Creating account...";

        try {

            const response = await fetch("/auth/register", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    name: name,
                    email: email,
                    password: password
                })

            });

            const data = await response.json();

            if (!response.ok) {

                showMessage(getErrorMessage(data), "error");

                return;
            }

            showMessage(
                "Account created successfully! Redirecting...",
                "success"
            );

            setTimeout(function() {

                window.location.href = "/login";

            }, 1200);

        } catch (error) {

            showMessage(
                "Unable to complete registration. Please try again.",
                "error"
            );

        } finally {

            button.disabled = false;
            button.textContent = "Create account";
        }

    });

}
