(() => {
  const chatWindow = document.getElementById("chat-window");
  const form = document.getElementById("chat-form");
  const input = document.getElementById("message-input");

  function appendMessage(text, sender) {
    if (!chatWindow) return;

    const row = document.createElement("div");
    row.className = `message-row ${sender}`;

    const bubble = document.createElement("div");
    bubble.className = `message-bubble ${sender}`;
    bubble.textContent = text;

    row.appendChild(bubble);
    chatWindow.appendChild(row);

    const meta = document.createElement("div");
    meta.className = `message-meta ${sender}`;
    meta.textContent = sender === "user" ? "You" : "Bot";
    chatWindow.appendChild(meta);

    chatWindow.scrollTop = chatWindow.scrollHeight;
  }

  async function sendMessage(message) {
    appendMessage(message, "user");
    input.value = "";
    input.focus();

    try {
      const res = await fetch("/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ message })
      });

      if (!res.ok) {
        let detail = "Something went wrong.";
        try {
          const data = await res.json();
          if (data && data.error) {
            detail = data.error;
          }
        } catch (_e) {
          // ignore JSON errors
        }
        appendMessage(detail, "bot");
        return;
      }

      const data = await res.json();
      appendMessage(data.reply || "No reply received.", "bot");
    } catch (err) {
      appendMessage("Network error. Please try again.", "bot");
      // eslint-disable-next-line no-console
      console.error(err);
    }
  }

  if (form && input) {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const value = input.value.trim();
      if (!value) return;
      sendMessage(value);
    });

    // Optional: send on Ctrl+Enter
    input.addEventListener("keydown", (e) => {
      if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) {
        e.preventDefault();
        const value = input.value.trim();
        if (!value) return;
        sendMessage(value);
      }
    });
  }

  // Initial welcome message from bot
  appendMessage(
    "Hi! I'm an NLTK-powered demo chatbot. Ask me something like \"Hi\", \"What can you do?\", or say \"Bye\".",
    "bot"
  );
})();


