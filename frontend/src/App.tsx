import React, { useState, useRef, useEffect } from "react";
import "./App.css";

interface Message {
  sender: "user" | "assistant";
  text: string;
  products?: any[];
}

function App() {
  const [messages, setMessages] = useState<Message[]>([
    {
      sender: "assistant",
      text: "Welcome to Beautiful Homes by Asian Paints! 🏠 I'm your interior design assistant, here to help you transform your home with love. How can I assist you today?",
    },
  ]);
  const [input, setInput] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const chatEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const handleSend = async () => {
    if (!input.trim() || isLoading) return;

    const userMsg: Message = { sender: "user", text: input };
    setMessages((msgs) => [...msgs, userMsg]);
    const currentInput = input;
    setInput("");
    setIsLoading(true);

    try {
      // Add timeout to the fetch request
      const controller = new AbortController();
      const timeoutId = setTimeout(() => controller.abort(), 30000); // 30 second timeout

      const res = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: currentInput }),
        signal: controller.signal,
      });

      clearTimeout(timeoutId);

      if (!res.ok) {
        throw new Error(`HTTP error! status: ${res.status}`);
      }

      const data = await res.json();
      setMessages((msgs) => [
        ...msgs,
        { sender: "assistant", text: data.response },
      ]);
    } catch (err) {
      let errorMessage =
        "Sorry, I'm having trouble connecting to our design experts.";

      if (err instanceof Error) {
        if (err.name === "AbortError") {
          errorMessage =
            "The request is taking longer than expected. Please try asking a simpler question or visit one of our 60+ stores for immediate assistance.";
        } else if (err.message.includes("Failed to fetch")) {
          errorMessage =
            "Unable to connect to our design assistant. Please check your internet connection or try again later.";
        }
      }

      setMessages((msgs) => [
        ...msgs,
        { sender: "assistant", text: errorMessage },
      ]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="chatgpt-container">
      <div className="chatgpt-header">
        🏠 Beautiful Homes by Asian Paints - AI Design Assistant
      </div>
      <div className="chatgpt-chat-window">
        {messages.map((msg, idx) => (
          <div key={idx} className={`chatgpt-message ${msg.sender}`}>
            <div className="chatgpt-bubble">{msg.text}</div>
            {msg.products && (
              <div className="product-suggestions">
                {msg.products.map((p, i) => (
                  <div className="product-card" key={i}>
                    <div className="product-title">{p.name}</div>
                    <div className="product-price">₹{p.price}</div>
                    {/* Add more product details here */}
                  </div>
                ))}
              </div>
            )}
          </div>
        ))}
        {isLoading && (
          <div className="chatgpt-message assistant">
            <div className="chatgpt-bubble loading">
              <div className="typing-indicator">
                <span></span>
                <span></span>
                <span></span>
              </div>
              Designing your perfect solution...
            </div>
          </div>
        )}
        <div ref={chatEndRef} />
      </div>
      <div className="chatgpt-input-row">
        <input
          className="chatgpt-input"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && handleSend()}
          placeholder={
            isLoading
              ? "Please wait..."
              : "Ask about interior design, modular kitchens, wardrobes, budget planning..."
          }
          disabled={isLoading}
        />
        <button
          className={`chatgpt-send ${isLoading ? "loading" : ""}`}
          onClick={handleSend}
          disabled={isLoading}
        >
          {isLoading ? "..." : "Send"}
        </button>
      </div>
    </div>
  );
}

export default App;
