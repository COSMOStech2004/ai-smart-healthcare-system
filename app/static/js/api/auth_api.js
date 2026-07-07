async function loginRequest(email, password) {

    const formData = new URLSearchParams();

    formData.append("username", email);

    formData.append("password", password);

    const response = await fetch(

        CONFIG.API_BASE_URL + "/auth/login",

        {

            method: "POST",

            headers: {

                "Content-Type":
                "application/x-www-form-urlencoded"

            },

            body: formData

        }

    );

    return response;

}



async function verifyEmailRequest(token) {

    const response = await fetch(

        CONFIG.API_BASE_URL + "/auth/verify-email",

        {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify({

                token: token

            })

        }

    );

    return response;

}

async function forgotPasswordRequest(email) {

    const response = await fetch(

        CONFIG.API_BASE_URL + "/auth/forgot-password",

        {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify({

                email: email

            })

        }

    );

    return response;

}


async function resetPasswordRequest(token, password) {

    const response = await fetch(

        CONFIG.API_BASE_URL + "/auth/reset-password",

        {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify({

                token: token,

                new_password: password

            })

        }

    );

    return response;

}


async function resendVerificationRequest(email) {

    const response = await fetch(

        CONFIG.API_BASE_URL + "/auth/resend-verification-email",

        {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify({

                email: email

            })

        }

    );

    return response;

}