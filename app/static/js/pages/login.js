const loginForm = document.getElementById("loginForm");

loginForm.addEventListener(

    "submit",

    async function(event){

        event.preventDefault();

        const email =
            document.getElementById("email").value;

        const password =
            document.getElementById("password").value;

        try{

            const response =
                await loginRequest(
                    email,
                    password
                );

            const data =
                await response.json();

          if (response.ok) {

    saveAccessToken(data.access_token);

    alert("Login Successful");

    window.location.href = "/patient-dashboard";

} else {

    if (
        data.detail &&
        data.detail.toLowerCase().includes("verify")
    ) {

        const resend = confirm(
            data.detail +
            "\n\nWould you like us to resend the verification email?"
        );

        if (resend) {

            const email = document.getElementById("email").value;

            const resendResponse =
                await resendVerificationRequest(email);

            const resendData =
                await resendResponse.json();

            alert(resendData.message);

        }

    } else {

        alert(data.detail);

    }

}
        }

        catch(error){

            console.error(error);

            alert("Server Error");

        }

    }

);