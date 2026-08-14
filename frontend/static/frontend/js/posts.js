const postsContainer = document.getElementById("posts-container");
const errorMessage = document.getElementById("error-message");
const logoutButton = document.getElementById("logout-button");


async function getPosts() {

    const token = localStorage.getItem("access_token");

    /*
    if (!token) {
        window.location.href = "/";
        return;
    }
    */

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

        const postElement = document.createElement("a");

        postElement.classList.add("post-card");

        postElement.href = `/blog/posts/${post.id}/`;


        const title = document.createElement("h3");
        title.textContent = post.title;


        const content = document.createElement("p");

        const preview = createPreview(post.content);

        content.textContent = preview;


        const readMore = document.createElement("span");

        readMore.classList.add("read-more");
        readMore.textContent = "Read more →";


        postElement.appendChild(title);
        postElement.appendChild(content);
        postElement.appendChild(readMore);


        postsContainer.appendChild(postElement);

    });
}

function createPreview(content, maxLength = 150) {

    if (content.length <= maxLength) {
        return content;
    }

    return content.substring(0, maxLength) + "...";
}

logoutButton.addEventListener("click", async function() {

    try {

        await fetch(
            "/api/users/logout/",
            {
                method: "POST"
            }
        );

    } catch (error) {

        console.error("Logout failed:", error);

    }
    
    localStorage.removeItem("access_token");
    localStorage.removeItem("user");
    
    window.location.href = "/";

});


getPosts();