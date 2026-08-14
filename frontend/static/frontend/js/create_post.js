const form = document.getElementById("create-post-form");
const errorMessage = document.getElementById("error-message");


form.addEventListener("submit", async function(event) {

    event.preventDefault();

    const token = localStorage.getItem("access_token");

    /* this is beign reinforced under django views
    if (!token) {
        window.location.href = "/";
        return;
    }
    */

    const title = document.getElementById("title").value;
    const content = document.getElementById("content").value;


    try {

        const response = await fetch(
            "/api/blog/create/",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json",
                    "Authorization": `Bearer ${token}`
                },

                body: JSON.stringify({
                    title: title,
                    content: content
                })
            }
        );


        const data = await response.json();


        if (!response.ok) {

            if (data.error) {
                throw new Error(data.error);
            }

            throw new Error("Failed to create post.");
        }


        window.location.href = "/blog/";


    } catch (error) {

        errorMessage.textContent = error.message;

    }

});