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
      text: "Hi! I am your shopping assistant. How can I help you today?",
    },
  ]);
  const [input, setInput] = useState("");
  const chatEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const handleSend = async () => {
    if (!input.trim()) return;
    const userMsg: Message = { sender: "user", text: input };
    setMessages((msgs) => [...msgs, userMsg]);
    setInput("");
    try {
      const res = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: input }),
      });
      const data = await res.json();
      setMessages((msgs) => [
        ...msgs,
        { sender: "assistant", text: data.response },
      ]);
    } catch (err) {
      setMessages((msgs) => [
        ...msgs,
        { sender: "assistant", text: "Error contacting backend." },
      ]);
    }
  };

  return (
    <div className="chatgpt-container">
      <div className="chatgpt-header">🛒 Smart AI Shopping Assistant</div>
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
        <div ref={chatEndRef} />
      </div>
      <div className="chatgpt-input-row">
        <input
          className="chatgpt-input"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && handleSend()}
          placeholder="Type your shopping query..."
        />
        <button className="chatgpt-send" onClick={handleSend}>
          Send
        </button>
      </div>
    </div>
  );
}

export default App;
