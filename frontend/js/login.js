// =========================================================
// LOGIN - API CONFIGURATION
// =========================================================

const API_BASE_URL = "";


// =========================================================
// LOGIN - DOM ELEMENTS
// =========================================================

const loginForm =
    document.getElementById(
        "login-form"
    );

const usernameInput =
    document.getElementById(
        "login-username"
    );

const passwordInput =
    document.getElementById(
        "login-password"
    );

const loginMessage =
    document.getElementById(
        "login-message"
    );


// =========================================================
// LOGIN
// =========================================================

loginForm.addEventListener(
    "submit",
    async event => {

        event.preventDefault();

        loginMessage.textContent =
            "Signing in...";


        try {

            const response =
                await fetch(
                    `${API_BASE_URL}/auth/login`,
                    {
                        method: "POST",

                        headers: {
                            "Content-Type":
                                "application/json"
                        },

                        body: JSON.stringify({
                            username:
                                usernameInput.value.trim(),

                            password:
                                passwordInput.value
                        })
                    }
                );


            const data =
                await response.json();


            if (!response.ok) {

                throw new Error(
                    data.detail ||
                    "Unable to login."
                );
            }


            saveAuthToken(
                data.access_token
            );

            saveAuthUsername(
                usernameInput.value.trim()
            );


            window.location.href =
                "dashboard.html";


        } catch (error) {

            loginMessage.textContent =
                error.message;
        }
    }
);
