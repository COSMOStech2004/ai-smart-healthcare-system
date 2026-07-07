async function registerRequest(userData) {

    const response = await fetch(

        CONFIG.API_BASE_URL + "/users/users",

        {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(userData)

        }

    );

    return response;

}