document.addEventListener("DOMContentLoaded", function () {

    const textarea = document.getElementById("message");
    const counter = document.getElementById("charCount");
    const status = document.querySelector(".typing-status");
    const form = document.getElementById("predictionForm");
    const button = document.getElementById("predictButton");

    if (textarea) {

        counter.textContent = textarea.value.length;

        textarea.addEventListener("input", function () {

            counter.textContent = textarea.value.length;

            status.textContent = "Typing...";

            clearTimeout(window.typingTimer);

            window.typingTimer = setTimeout(function () {

                status.textContent = "Ready";

            }, 800);

        });

    }

    if (form) {

        form.addEventListener("submit", function () {

            button.disabled = true;

            button.innerHTML =
                '<i class="fa-solid fa-spinner fa-spin"></i> Analyzing...';

        });

    }

});