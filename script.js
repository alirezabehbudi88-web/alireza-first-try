
const contactForm = document.getElementById("contactForm");
const formMessage = document.getElementById("formMessage");
const submitButton = document.getElementById("submitButton");

// وقتی فرم ارسال می‌شود
contactForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    const formData = new FormData(contactForm);

    const data = {
        name: formData.get("name"),
        email: formData.get("email"),
        message: formData.get("message")
    };

    formMessage.textContent = "در حال ارسال پیام...";
    submitButton.disabled = true;

    try {

        const response = await fetch("/contact", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        formMessage.textContent = result.message;

        if (response.ok && result.success) {
            contactForm.reset();
        }

    } catch (error) {

        formMessage.textContent = "ارتباط با سرور برقرار نشد.";
        console.error(error);

    }

    submitButton.disabled = false;

});
