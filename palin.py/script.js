const dataContainer = document.getElementById("data-container");

function fetchData() {
    fetch("https://jsonplaceholder.typicode.com/posts/1")
        .then(response => {
            if (!response.ok) {
                throw new Error("Failed to fetch data");
            }
            return response.json();
        })
        .then(data => {
            const { title, body } = data;
            dataContainer.innerHTML = `<h2>${title}</h2><p>${body}</p>`;
        })
        .catch(error => {
            console.error("Error fetching data:", error.message);
        });
}

fetchData();

setInterval(fetchData, 5000);

window.addEventListener("unload", () => {
    clearInterval(intervalId);
});
