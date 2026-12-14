const API_BASE_URL = "";

function getToken() {
    return localStorage.getItem("access_token");
}

function saveToken(token) {
    localStorage.setItem("access_token", token);
}

function removeToken() {
    localStorage.removeItem("access_token");
}

function isLoggedIn() {
    return Boolean(getToken());
}

async function authFetch(url, options = {}) {
    const token = getToken();

    const headers = {
        ...options.headers
    };

    if (token) {
        headers.Authorization = `Bearer ${token}`;
    }

    return fetch(API_BASE_URL + url, {
        ...options,
        headers
    });
}

function logout() {
    removeToken();
    window.location.href = "/login";
}
