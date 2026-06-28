// Agriculture Rainwater Management System

document.addEventListener("DOMContentLoaded", () => {
    console.log("Rainwater Management System Loaded");

    const form = document.querySelector("form");

    if (form) {
        form.addEventListener("submit", (e) => {

            const rainfall =
                parseFloat(
                    document.querySelector(
                        'input[name="rainfall"]'
                    ).value
                );

            const storage =
                parseFloat(
                    document.querySelector(
                        'input[name="storage"]'
                    ).value
                );

            if (rainfall < 0 || storage < 0) {
                alert("Values cannot be negative!");
                e.preventDefault();
            }
        });
    }
});