const registerForm = document.getElementById("registerForm");

if (registerForm) {

    registerForm.addEventListener("submit", async function (event) {

        event.preventDefault();

        const password = document.getElementById("password").value;
        const confirmPassword = document.getElementById("confirm_password").value;

        if (password !== confirmPassword) {
            alert("Passwords do not match.");
            return;
        }

        const userData = {

            name: document.getElementById("full_name").value,

            age: Number(document.getElementById("age").value),

            email: document.getElementById("email").value,

            password: password

        };

        try {

            const response = await registerRequest(userData);

            const data = await response.json();

            if (response.ok) {

                alert(
                    "Registration successful! Please check your email to verify your account."
                );

                window.location.href = "/login";

            } else {

                alert(data.detail);

            }

        } catch (error) {

            console.error(error);

            alert("Something went wrong.");

        }

    });

}