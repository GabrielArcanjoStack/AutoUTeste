async function processEmail() {
    const text = document.getElementById("emailText").value.trim();

    if (!text) {
        alert("⚠️ Por favor, digite algum texto antes de enviar!");
        return;
    }

    try {
        const response = await fetch("http://127.0.0.1:5000/process", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ text })  // campo "text" para coincidir com o backend
        });

        const data = await response.json();

        // Atualiza o HTML com os resultados
        document.getElementById("category").innerText = data.category || "---";
        document.getElementById("response").innerText = data.response || "---";
    } catch (err) {
        console.error(err);
        alert("❌ Erro ao conectar com o servidor. Tente novamente.");
    }
}
