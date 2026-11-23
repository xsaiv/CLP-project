// ============================================================
// PHISHGUARD - ACCOUNT PAGE
// ============================================================

const API_BASE_URL = "";


// ============================================================
// DOM ELEMENTS
// ============================================================

const accountLoginView =
    document.getElementById("account-login-view");

const accountRegisterView =
    document.getElementById("account-register-view");

const authenticatedAccountSection =
    document.getElementById("account-authenticated");

const accountUsername =
    document.getElementById("account-username");

const loginForm =
    document.getElementById("account-login-form");

const registerForm =
    document.getElementById("account-register-form");

const loginMessage =
    document.getElementById("account-login-message");

const registerMessage =
    document.getElementById("account-register-message");

const showRegisterButton =
    document.getElementById("show-register-button");

const logoutButton =
    document.getElementById("account-logout-button");


// ============================================================
// VIEW HELPERS
// ============================================================

function showLoginView() {

    accountLoginView.hidden = false;
    accountRegisterView.hidden = true;
    authenticatedAccountSection.hidden = true;
}


function showRegisterView() {

    accountLoginView.hidden = true;
    accountRegisterView.hidden = false;
    authenticatedAccountSection.hidden = true;
}


if (showRegisterButton) {

    showRegisterButton.addEventListener(
        "click",
        event => {

            event.preventDefault();

            loginMessage.textContent = "";
            registerMessage.textContent = "";

            showRegisterView();
        }
    );
}


// ============================================================
// ACCOUNT STATE
// ============================================================

function updateAccountState() {

    if (isAuthenticated()) {

        accountLoginView.hidden = true;
        accountRegisterView.hidden = true;

        authenticatedAccountSection.hidden = false;

        accountUsername.textContent =
            getAuthUsername() || "Authenticated user";

    } else {

        showLoginView();
    }
}


// ============================================================
// LOGIN
// ============================================================

loginForm.addEventListener(
    "submit",
    async event => {

        event.preventDefault();

        loginMessage.textContent =
            "Signing in...";

        const username =
            document
                .getElementById("account-login-username")
                .value
                .trim();

        const password =
            document
                .getElementById("account-login-password")
                .value;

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
                            username: username,
                            password: password
                        })
                    }
                );

            const data =
                await response.json();

            if (!response.ok) {

                throw new Error(
                    data.detail ||
                    "Unable to log in."
                );
            }

            saveAuthToken(
                data.access_token
            );

            saveAuthUsername(
                username
            );

            loginMessage.textContent = "";

            loginForm.reset();

            updateAccountState();

        } catch (error) {

            loginMessage.textContent =
                error.message;
        }
    }
);


// ============================================================
// REGISTRATION
// ============================================================

registerForm.addEventListener(
    "submit",
    async event => {

        event.preventDefault();

        registerMessage.textContent =
            "Creating account...";

        const username =
            document
                .getElementById("account-register-username")
                .value
                .trim();

        const password =
            document
                .getElementById("account-register-password")
                .value;

        try {

            const response =
                await fetch(
                    `${API_BASE_URL}/auth/register`,
                    {
                        method: "POST",

                        headers: {
                            "Content-Type":
                                "application/json"
                        },

                        body: JSON.stringify({
                            username: username,
                            password: password
                        })
                    }
                );

            const data =
                await response.json();

            if (!response.ok) {

                throw new Error(
                    data.detail ||
                    "Unable to create account."
                );
            }

            registerForm.reset();

            showLoginView();

            document
                .getElementById("account-login-username")
                .value = username;

            loginMessage.textContent =
                "Account created successfully. Please log in.";

        } catch (error) {

            registerMessage.textContent =
                error.message;
        }
    }
);


// ============================================================
// LOGOUT
// ============================================================

if (logoutButton) {

    logoutButton.addEventListener(
        "click",
        () => {

            clearAuthToken();

            loginMessage.textContent =
                "You have been logged out.";

            updateAccountState();
        }
    );
}


// ============================================================
// INITIAL STATE
// ============================================================

updateAccountState();
