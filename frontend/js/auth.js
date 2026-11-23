// =========================================================
// PHISHGUARD - AUTHENTICATION HELPERS
// =========================================================


const AUTH_TOKEN_KEY =
    "phishguard_access_token";

const AUTH_USERNAME_KEY =
    "phishguard_username";

// Store JWT for the current browser session.
function saveAuthToken(token) {

    sessionStorage.setItem(
        AUTH_TOKEN_KEY,
        token
    );
}


// Store the authenticated username for the current browser session.
function saveAuthUsername(username) {

    sessionStorage.setItem(
        AUTH_USERNAME_KEY,
        username
    );
}


// Retrieve the authenticated username.
function getAuthUsername() {

    return sessionStorage.getItem(
        AUTH_USERNAME_KEY
    );
}

// Retrieve current JWT.
function getAuthToken() {

    return sessionStorage.getItem(
        AUTH_TOKEN_KEY
    );
}


// Remove current JWT.
function clearAuthToken() {

    sessionStorage.removeItem(
        AUTH_TOKEN_KEY
    );

    sessionStorage.removeItem(
        AUTH_USERNAME_KEY
    );
}


// Check whether a token exists.
function isAuthenticated() {

    return Boolean(
        getAuthToken()
    );
}


// Build Authorization headers for protected requests.
function getAuthHeaders() {

    const token =
        getAuthToken();

    if (!token) {

        return {};
    }

    return {
        Authorization:
            `Bearer ${token}`
    };
}


// Redirect unauthenticated users to Login.
function requireAuthentication() {

    if (!isAuthenticated()) {

        window.location.href =
            "account.html";

        return false;
    }

    return true;
}


// Logout current user.
function logoutUser() {

    clearAuthToken();

    window.location.href =
        "account.html";
}
