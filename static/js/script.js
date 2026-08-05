const video = document.getElementById("bg-video");

const navLinks = document.querySelectorAll(".nav-links a");

navLinks.forEach(link => {

    link.addEventListener("mouseenter", () => {

        video.style.filter = "brightness(70%)";

    });

    link.addEventListener("mouseleave", () => {

        video.style.filter = "brightness(45%)";

    });

});