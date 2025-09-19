window.onload = function() {
    const { useState, useEffect, useRef, useLayoutEffect } = React;
    
    const API_BASE_URL = 'http://127.0.0.1:8000';
    
    const Pages = {
        LOGIN: 'login',
        REGISTER: 'register',
        CHAT: 'chat',
    };

    const MessageBubble = ({ sender, text, children }) => {
        const ref = useRef(null);
        useLayoutEffect(() => {
            if (!ref.current) return;
            const observer = new IntersectionObserver((entries) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        entry.target.classList.add('slide-up-in');
                        observer.unobserve(entry.target);
                    }
                });
            }, { threshold: 0.1 });
            observer.observe(ref.current);
            return () => { observer.disconnect(); };
        }, []);

        return (
            <div ref={ref} className={`flex ${sender === 'user' ? 'justify-end' : 'justify-start'} my-4`}>
                <div
                    className={`max-w-xs md:max-w-md lg:max-w-lg p-4 rounded-3xl shadow-lg border
                        ${sender === 'user' ? 'bg-indigo-600 text-white border-indigo-600 rounded-br-lg' : 'glassmorphism text-gray-200 border-gray-600 rounded-bl-lg'}`}
                >
                    <p className="text-sm break-words whitespace-pre-wrap">{text}</p>
                    {children}
                </div>
            </div>
        );
    };

    const PredictionList = ({ predictions }) => (
        <div className="mt-4 w-full space-y-3">
            {predictions.map((p, index) => (
                <div
                    key={index}
                    className={`p-5 rounded-xl shadow-md border-2 glassmorphism hover-glow prediction-${p.color}`}
                >
                    <div className="flex items-center justify-between">
                        <span className="font-semibold text-lg professional-font">{p.disease}</span>
                        <span className="text-sm opacity-80 professional-font">{Math.round(p.score * 100)}%</span>
                    </div>
                </div>
            ))}
        </div>
    );

    const ChatPage = ({ setPage, setToken }) => {
        const [messages, setMessages] = useState([
            { sender: 'bot', text: 'Hello! Please tell me your symptoms in one sentence.' }
        ]);
        const [inputValue, setInputValue] = useState('');
        const [predictions, setPredictions] = useState([]);
        const chatWindowRef = useRef(null);
        const sessionId = useRef("session-" + Math.random().toString(36).substring(2, 9));

        useLayoutEffect(() => {
            if (chatWindowRef.current) {
                chatWindowRef.current.scrollTop = chatWindowRef.current.scrollHeight;
            }
        }, [messages, predictions]);

        const handleSendMessage = async (e) => {
            e.preventDefault();
            if (!inputValue.trim()) return;
            const userMsg = inputValue;
            setMessages(prev => [...prev, { sender: 'user', text: userMsg }]);
            setInputValue('');

            try {
                // Step 1: Extract
                const resExtract = await fetch(`${API_BASE_URL}/chat/extract`, {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ session_id: sessionId.current, text: userMsg })
                });
                const dataExtract = await resExtract.json();
                console.log("Extract:", dataExtract);

                // Step 2: Ask Next
                const resNext = await fetch(`${API_BASE_URL}/chat/ask_next`, {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ session_id: sessionId.current })
                });
                const dataNext = await resNext.json();
                console.log("Ask Next:", dataNext);

                if (dataNext.next_question) {
                    setMessages(prev => [...prev, { sender: 'bot', text: `Do you have ${dataNext.next_question}?` }]);
                } else {
                    // Step 3: Predict
                    const resPred = await fetch(`${API_BASE_URL}/chat/predict`, {
                        method: "POST",
                        headers: { "Content-Type": "application/json" },
                        body: JSON.stringify({ session_id: sessionId.current, top_k: 5 })
                    });
                    const dataPred = await resPred.json();
                    console.log("Predict:", dataPred);

                    setMessages(prev => [...prev, { sender: 'bot', text: "Here are possible conditions:" }]);
                    setPredictions(dataPred.predictions || []);
                }
            } catch (err) {
                console.error("Chat error:", err);
                setMessages(prev => [...prev, { sender: 'bot', text: "⚠️ Error connecting to backend." }]);
            }
        };

        return (
            <div className="flex flex-col h-screen text-gray-200">
                <header className="p-6 flex items-center justify-between glassmorphism border-b border-gray-700">
                    <h1 className="text-2xl font-bold professional-font tracking-wide text-blue-400">
                        NeuroBot
                    </h1>
                    <button 
                        onClick={() => { localStorage.removeItem('token'); setToken(null); setPage(Pages.LOGIN); }}
                        className="text-sm px-4 py-2 rounded-full font-semibold glassmorphism hover-glow transition-all"
                    >
                        Logout
                    </button>
                </header>

                <div ref={chatWindowRef} className="flex-1 overflow-y-auto p-6 custom-scrollbar">
                    {messages.map((msg, index) => (
                        <MessageBubble key={index} sender={msg.sender} text={msg.text} />
                    ))}
                    {predictions.length > 0 && (
                        <PredictionList predictions={predictions} />
                    )}
                </div>

                <div className="p-6 glassmorphism border-t border-gray-700">
                    <form onSubmit={handleSendMessage} className="flex items-center space-x-4">
                        <input
                            type="text"
                            value={inputValue}
                            onChange={(e) => setInputValue(e.target.value)}
                            className="flex-1 p-4 rounded-full bg-gray-800 text-gray-100 focus:outline-none focus:ring-2 focus:ring-blue-500 transition-colors professional-font glassmorphism hover-glow"
                            placeholder="Type your symptoms..."
                        />
                        <button
                            type="submit"
                            className="p-4 rounded-full bg-blue-600 text-white shadow-lg hover:bg-blue-500 transition-all hover-glow"
                        >
                            Send
                        </button>
                    </form>
                </div>
            </div>
        );
    };

    // LoginPage and RegisterPage remain same (still use /auth/login, /auth/register)

    const App = () => {
        const [token, setToken] = useState(localStorage.getItem('token'));
        const [page, setPage] = useState(token ? Pages.CHAT : Pages.LOGIN);

        useEffect(() => {
            if (token) setPage(Pages.CHAT);
        }, [token]);

        switch (page) {
            case Pages.LOGIN: return <LoginPage setPage={setPage} setToken={setToken} />;
            case Pages.REGISTER: return <RegisterPage setPage={setPage} />;
            case Pages.CHAT: return <ChatPage setPage={setPage} token={token} setToken={setToken} />;
            default: return <LoginPage setPage={setPage} setToken={setToken} />;
        }
    };
    
    const root = ReactDOM.createRoot(document.getElementById("root"));
    root.render(<App />);

};
