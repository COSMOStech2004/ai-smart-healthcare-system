async function getPatientDashboard() {

    const token = localStorage.getItem(CONFIG.ACCESS_TOKEN_KEY);

    const response = await fetch(

        CONFIG.API_BASE_URL + "/patient/dashboard",

        {
            method: "GET",

            headers: {

                "Authorization": "Bearer " + token,

                "Content-Type": "application/json"

            }

        }

    );

    return response;
}