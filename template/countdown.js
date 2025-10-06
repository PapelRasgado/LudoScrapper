function startCountdown(element) {
    const endTimeStr = element.getAttribute("data-dt_hr_fim");
    const endTime = new Date(endTimeStr).getTime();

    function updateCountdown() {
        const now = new Date().getTime();
        const diff = endTime - now;

        if (diff <= 0) {
            element.textContent = "Terminado";
            clearInterval(timer);
            return;
        }

        const hours = Math.floor(diff / (1000 * 60 * 60));
        const minutes = Math.floor((diff % (1000 * 60 * 60)) / (1000 * 60));
        const seconds = Math.floor((diff % (1000 * 60)) / 1000);

        element.textContent =
            String(hours).padStart(2, "0") + "h " +
            String(minutes).padStart(2, "0") + "m " +
            String(seconds).padStart(2, "0") + "s";
    }

    updateCountdown();
    const timer = setInterval(updateCountdown, 1000);
}

document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll(".count-down").forEach(startCountdown);
});