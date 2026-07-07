const params = new URLSearchParams(window.location.search);

const token = params.get("token");

const title = document.getElementById("verificationTitle");

const message = document.getElementById("verificationMessage");

(async function () {

    if (!token) {

        title.innerText = "Invalid Link";

        message.innerText = "Verification token is missing.";

        return;

    }

    try {

        const response = await verifyEmailRequest(token);

        const data = await response.json();

        if (response.ok) {

            title.innerText = "Email Verified";

            message.innerText = data.message;

        } else {

            title.innerText = "Verification Failed";

            message.innerText = data.detail;

        }

    } catch (error) {

        title.innerText = "Server Error";

        message.innerText = "Please try again later.";

    }

})();