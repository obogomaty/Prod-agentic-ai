// import { useState } from "react";

// export default function App() {
//   const [input, setInput] = useState("");
//   const [output, setOutput] = useState("");

//   const send = async () => {
//     setOutput("");

//     const res = await fetch("http://127.0.0.1:8000/chat-stream", {
//       method: "POST",
//       headers: { "Content-Type": "application/json" },
//       body: JSON.stringify({ message: input })
//     });

//     const reader = res.body.getReader();
//     const decoder = new TextDecoder();

//     while (true) {
//       const { value, done } = await reader.read();
//       if (done) break;

//       setOutput(prev => prev + decoder.decode(value));
//     }
//   };

//   return (
//     <div style={{ padding: 20 }}>
//       <h2>Production AI Agent</h2>

//       <input
//         value={input}
//         onChange={(e) => setInput(e.target.value)}
//       />

//       <button onClick={send}>Ask</button>

//       <p>{output}</p>
//     </div>
//   );
// }




import { useState } from "react";

export default function App() {
  const [input, setInput] = useState("");
  const [output, setOutput] = useState("");

  const send = async () => {
    setOutput("");

    const res = await fetch("http://127.0.0.1:8000/chat-stream", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: input })
    });

    const reader = res.body.getReader();
    const decoder = new TextDecoder();

    // ✅ FIXED STREAM LOOP
    while (true) {
      const { value, done } = await reader.read();
      if (done) break;

      const chunk = decoder.decode(value);

      const clean = chunk
        .replaceAll("data:", "")
        .replaceAll("\n", "")
        .trim();

      setOutput(prev => prev + clean + " ");
    }
  };

  return (
    <div style={{ padding: 20 }}>
      <h2>Production AI Agent</h2>

      <input
        value={input}
        onChange={(e) => setInput(e.target.value)}
        style={{ padding: "8px", width: "300px" }}
      />

      <button onClick={send} style={{ marginLeft: "10px" }}>
        Ask
      </button>

      <p style={{ marginTop: "20px", whiteSpace: "pre-wrap" }}>
        {output}
      </p>
    </div>
  );
}
  
