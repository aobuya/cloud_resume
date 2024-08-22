window.addEventListener('DOMContentLoaded', (event) => {
    getVisitCount();
});

const functionApi = 'https://cloud-counter.azurewebsites.net/api/GetResumeCounter?code=XYg0U0s5KfNoGFDgyN0M59sI0-s2rXAm5AV5cNi4a4RpAzFuSl-kPg%3D%3D';

const getVisitCount = () => {
    fetch(functionApi)
        .then(response => response.json())
        .then(data => {
            console.log("Website called function");
            const count = data.count;
            document.getElementById("counter").innerText = count;
        })
        .catch(error => {
            console.error(error);
        });
};

