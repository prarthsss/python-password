const lengthSlider = document.getElementById("length");
const lengthValue = document.getElementById("lengthValue");
const passwordField = document.getElementById("password");
const message = document.getElementById("message");

lengthSlider.addEventListener("input", () => {
    lengthValue.textContent = lengthSlider.value;
});

document.getElementById("generateButton").addEventListener("click", async () => {
    message.textContent = "";

    const settings = {
        length: Number(lengthSlider.value),
        letters: document.getElementById("letters").checked,
        numbers: document.getElementById("numbers").checked,
        symbols: document.getElementById("symbols").checked
    };

    try {
        const response = await fetch("/generate", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(settings)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Could not generate password.");
        }

        passwordField.value = result.password;
        message.textContent = "Password generated successfully!";
    } catch (error) {
        message.textContent = error.message;
    }
});

document.getElementById("copyButton").addEventListener("click", async () => {
    if (!passwordField.value) {
        message.textContent = "Generate a password first.";
        return;
    }

    try {
        await navigator.clipboard.writeText(passwordField.value);
        message.textContent = "Password copied!";
    } catch {
        passwordField.select();
        document.execCommand("copy");
        message.textContent = "Password copied!";
    }
});
