
document.addEventListener("DOMContentLoaded", function () {

    // Mobile sidebar navigation
    const menuToggle = document.getElementById("menuToggle");
    const sidebar = document.querySelector(".sidebar");

    if (menuToggle && sidebar) {

        menuToggle.addEventListener("click", function () {
            sidebar.classList.toggle("open");
        });

        // Close sidebar after selecting a navigation link
        const sidebarLinks = sidebar.querySelectorAll("a");

        sidebarLinks.forEach(function (link) {
            link.addEventListener("click", function () {
                sidebar.classList.remove("open");
            });
        });

        // Close sidebar when clicking outside it
        document.addEventListener("click", function (event) {
            const clickedInsideSidebar = sidebar.contains(event.target);
            const clickedMenuButton = menuToggle.contains(event.target);

            if (!clickedInsideSidebar && !clickedMenuButton) {
                sidebar.classList.remove("open");
            }
        });
    }

    // Prediction form submission
    const forms = document.querySelectorAll("form");

    forms.forEach(function (form) {

        form.addEventListener("submit", function () {

            const button = form.querySelector('button[type="submit"]');

            if (button) {
                button.disabled = true;
                button.textContent = "Calculating estimate...";
            }

        });

    });

});
