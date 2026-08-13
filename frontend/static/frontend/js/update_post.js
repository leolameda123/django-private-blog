const form = document.getElementById("update-post-form");
const titleInput = document.getElementById("title");
const contentInput = document.getElementById("content");
const errorMessage = document.getElementById("error-message");
const token = localStorage.getItem("access_token");
const pathParts = window.location.pathname.split("/");
const postId = pathParts[3];


async function getPost() {

    try {

        const response = await fetch(
            `/api/blog/posts/${postId}/`,
            {
                method: "GET",

                headers: {
                    "Authorization": `Bearer ${token}`
                }
            }
        );


        const post = await response.json();


        if (!response.ok) {

            throw new Error(
                post.error || "Could not retrieve post."
            );

        }


        titleInput.value = post.title;

        contentInput.value = post.content;


    } catch (error) {

        errorMessage.textContent = error.message;

    }

}


getPost();

form.addEventListener("submit", async function(event) {

    event.preventDefault();


    const title = titleInput.value;

    const content = contentInput.value;


    try {

        const response = await fetch(
            `/api/blog/posts/${postId}/update/`,
            {
                method: "PUT",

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

            throw new Error(
                data.error || "Could not update post."
            );

        }


        window.location.href = `/blog/posts/${postId}/`;

    } catch (error) {

        errorMessage.textContent = error.message;

    }

});