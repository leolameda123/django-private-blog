const postsContainer = document.getElementById("posts-container");
const errorMessage = document.getElementById("error-message");
const logoutButton = document.getElementById("logout-button");


async function getPosts() {

    const token = localStorage.getItem("access_token");

    if (!token) {
        window.location.href = "/";
        return;
    }

    try {

        const response = await fetch(
            "/api/blog/",
            {
                method: "GET",

                headers: {
                    "Authorization": `Bearer ${token}`
                }
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Failed to get posts");
        }

        displayPosts(data);

    } catch (error) {

        errorMessage.textContent = error.message;
    }
}


function displayPosts(posts) {

    postsContainer.innerHTML = "";

    posts.forEach(function(post) {

        const postElement = document.createElement("div");

        postElement.classList.add("post-card");

        postElement.innerHTML = `
            <h3>${post.title}</h3>
            <p>${post.content}</p>
        `;

        postsContainer.appendChild(postElement);
    });
}


logoutButton.addEventListener("click", function() {

    localStorage.removeItem("access_token");

    window.location.href = "/";

});


getPosts();