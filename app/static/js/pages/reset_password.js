const resetPasswordForm =
    document.getElementById("resetPasswordForm");

const params =
    new URLSearchParams(window.location.search);

const token =
    params.get("token");

resetPasswordForm.addEventListener(

    "submit",

    async function (event) {

        event.preventDefault();

        const password =
            document.getElementById("password").value;

        const confirmPassword =
            document.getElementById("confirm_password").value;

        if (password !== confirmPassword) {

            alert("Passwords do not match.");

            return;

        }

        try {

            const response =
                await resetPasswordRequest(
                    token,
                    password
                );

            const data =
                await response.json();

            alert(data.message);

            if (response.ok) {

                window.location.href = "/login";

            }

        } catch (error) {

            console.error(error);

            alert("Server Error");

        }

    }

);