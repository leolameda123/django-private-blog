const registerForm = document.getElementById("register-form");

const errorMessage = document.getElementById("error-message");


registerForm.addEventListener("submit", async function(event) {

    event.preventDefault();


    const formData = new FormData(registerForm);


    const data = {

        username: formData.get("username"),

        email: formData.get("email"),

        first_name: formData.get("first_name"),

        last_name: formData.get("last_name"),

        password: formData.get("password")

    };


    try {

        const response = await fetch(
            "/api/users/register/",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify(data)
            }
        );


        const result = await response.json();


        if (!response.ok) {

            throw new Error(
                result.error || "Registration failed."
            );

        }


        window.location.href = "/";


    } catch (error) {

        errorMessage.textContent = error.message;

    }

});