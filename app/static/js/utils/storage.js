function saveAccessToken(token){

    localStorage.setItem(
        CONFIG.ACCESS_TOKEN_KEY,
        token
    );

}

function getAccessToken(){

    return localStorage.getItem(
        CONFIG.ACCESS_TOKEN_KEY
    );

}

function removeAccessToken(){

    localStorage.removeItem(
        CONFIG.ACCESS_TOKEN_KEY
    );

}