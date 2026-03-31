// === Status Filter (Agent List Page) ===
document.addEventListener("DOMContentLoaded", function () {
    var filterBar = document.getElementById("filterBar");
    if (filterBar) {
        var buttons = filterBar.querySelectorAll(".filter-btn");
        var rows = document.querySelectorAll("#agentTableBody tr");

        buttons.forEach(function (btn) {
            btn.addEventListener("click", function () {
                var filter = btn.dataset.filter;
                buttons.forEach(function (b) { b.classList.remove("active"); });
                btn.classList.add("active");

                rows.forEach(function (row) {
                    if (filter === "all" || row.dataset.status === filter) {
                        row.style.display = "";
                    } else {
                        row.style.display = "none";
                    }
                });
            });
        });
    }

    // === Temperature Slider (Create Agent Page) ===
    var tempSlider = document.getElementById("temperature");
    var tempValue = document.getElementById("tempValue");
    if (tempSlider && tempValue) {
        tempSlider.addEventListener("input", function () {
            tempValue.textContent = tempSlider.value;
        });
    }
});

// === Delete Confirmation ===
function confirmDelete() {
    return confirm("Are you sure you want to delete this agent? This action cannot be undone.");
}
