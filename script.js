// STUDENT SEARCH FUNCTION

const searchInput = document.getElementById("searchInput");

if (searchInput) {
searchInput.addEventListener("keyup", function () {

    let searchValue = this.value.toLowerCase();

    let rows = document.querySelectorAll("#studentTable tbody tr");

    rows.forEach(function (row) {

        let studentDetails = row.textContent.toLowerCase();

        if (studentDetails.includes(searchValue)) {
            row.style.display = "";
        } else {
            row.style.display = "none";
        }

    });

});

}

// FORM VALIDATION

const studentForm = document.querySelector(".student-form");

if (studentForm) {
studentForm.addEventListener("submit", function (event) {

    const name = document.querySelector('input[name="name"]').value.trim();
    const roll = document.querySelector('input[name="roll"]').value.trim();
    const email = document.querySelector('input[name="email"]').value.trim();

    if (!name || !roll || !email) {
        alert("Please fill all required student details.");
        event.preventDefault();
    }

});

}

// WELCOME MESSAGE

console.log("EduManage Dashboard Loaded Successfully!");