const resendForm =
    document.getElementById("resendVerificationForm");

resendForm.addEventListener(

    "submit",

    async function(event){

        event.preventDefault();

        const email =
            document.getElementById("email").value;

        try{

            const response =
                await resendVerificationRequest(email);

            const data =
                await response.json();

            alert(data.message);

            if(response.ok){

                window.location.href="/login";

            }

        }

        catch(error){

            console.error(error);

            alert("Server Error");

        }

    }

);