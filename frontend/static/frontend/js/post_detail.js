const postContainer = document.getElementById("post-container");
const postActions = document.getElementById("post-actions");
const errorMessage = document.getElementById("error-message");


const token = localStorage.getItem("access_token");

const user = JSON.parse(
    localStorage.getItem("user")
);


const pathParts = window.location.pathname.split("/");

const postId = pathParts[3]

if (!token) {

    window.location.href = "/";

} else {

    getPost();

}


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


        const data = await response.json();


        if (!response.ok) {

            throw new Error(
                data.error || "Failed to get post."
            );

        }


        displayPost(data);


    } catch (error) {

        errorMessage.textContent = error.message;

    }

}


function displayPost(post) {

    postContainer.innerHTML = "";


    const title = document.createElement("h2");
    title.textContent = post.title;


    const content = document.createElement("p");
    content.textContent = post.content;


    const created = document.createElement("p");
    created.textContent = `Created: ${post.created_at}`;


    const updated = document.createElement("p");
    updated.textContent = `Updated: ${post.updated_at}`;


    postContainer.appendChild(title);
    postContainer.appendChild(content);
    postContainer.appendChild(created);
    postContainer.appendChild(updated);


    if (user && post.author === user.id) {

        displayActions();

    }

}

function displayActions() {

    const editButton = document.createElement("a");

    editButton.href = `/blog/posts/${postId}/update/`;

    editButton.classList.add("button");

    editButton.textContent = "Edit";


    const deleteButton = document.createElement("button");

    deleteButton.classList.add("button");

    deleteButton.textContent = "Delete";

    deleteButton.addEventListener("click", async function() {

    const confirmed = confirm(
        "Are you sure you want to delete this post?"
    );

    if (!confirmed) {
        return;
    }


    try {

        const response = await fetch(
            `/api/blog/posts/${postId}/delete/`,
            {
                method: "DELETE",

                headers: {
                    "Authorization": `Bearer ${token}`
                }
            }
        );

        if (!response.ok) {
            const data = await response.json();
            
            throw new Error(
                data.error || "Could not delete post."
            );

        }


        window.location.href = "/blog/";


    } catch (error) {

        errorMessage.textContent = error.message;

    }
    });

    postActions.appendChild(editButton);
    postActions.appendChild(deleteButton);

}