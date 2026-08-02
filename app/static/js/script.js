const messages = document.getElementById("messages");
const input = document.getElementById("prompt");
const sendBtn = document.getElementById("sendBtn");

// =============================
// Add User Message
// =============================
function addUserMessage(text) {
    const div = document.createElement("div");
    div.className = "user-message";

    div.innerHTML = `
        <div class="text">${text}</div>
    `;

    messages.appendChild(div);
    scrollToBottom();
}

// =============================
// Add Bot Message
// =============================
function addBotMessage(text) {
    const div = document.createElement("div");
    div.className = "bot-message";

    div.innerHTML = `
        <div class="avatar">🤖</div>
        <div class="text">${text}</div>
    `;

    messages.appendChild(div);
    scrollToBottom();
}

// =============================
// Typing Animation
// =============================
function typing() {

    const div = document.createElement("div");

    div.className = "bot-message";

    div.id = "typing";

    div.innerHTML = `
        <div class="avatar">🤖</div>

        <div class="text">
            <div class="typing-box">
                <span></span>
                <span></span>
                <span></span>
            </div>
        </div>
    `;

    messages.appendChild(div);

    scrollToBottom();
}

// =============================
// Remove Typing
// =============================
function removeTyping() {
    const typingBox = document.getElementById("typing");

    if (typingBox) {
        typingBox.remove();
    }
}

// =============================
// Scroll
// =============================
function scrollToBottom() {
    messages.scrollTop = messages.scrollHeight;
}

// =============================
// Send Message
// =============================
async function sendMessage() {

    const text = input.value.trim();

    if (text === "") return;

    addUserMessage(text);

    input.value = "";

    typing();

    try {

        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: text
            })
        });

        if (!response.ok) {
            throw new Error("Server Error");
        }

        const data = await response.json();

        removeTyping();

        addBotMessage(data.response);

    } catch (error) {

        console.error(error);

        removeTyping();

        addBotMessage("❌ Error: Unable to connect to AI.");
    }
}

// =============================
// Button Click
// =============================
sendBtn.addEventListener("click", () => {
    sendMessage();
});

// =============================
// Enter Key
// =============================
input.addEventListener("keydown", (e) => {

    if (e.key === "Enter" && !e.shiftKey) {

        e.preventDefault();

        sendMessage();
    }

});
<script>

const canvas=document.getElementById("matrix");

const ctx=canvas.getContext("2d");

canvas.width=window.innerWidth;
canvas.height=window.innerHeight;

const letters="01ABCDEFGHIJKLMNOPQRSTUVWXYZ#$%&@";

const fontSize=16;

const columns=canvas.width/fontSize;

const drops=[];

for(let x=0;x<columns;x++){

drops[x]=1;

}

function draw(){

ctx.fillStyle="rgba(0,0,0,0.05)";

ctx.fillRect(0,0,canvas.width,canvas.height);

ctx.fillStyle="#00ff41";

ctx.font=fontSize+"px monospace";

for(let i=0;i<drops.length;i++){

const text=letters[Math.floor(Math.random()*letters.length)];

ctx.fillText(text,i*fontSize,drops[i]*fontSize);

if(drops[i]*fontSize>canvas.height && Math.random()>0.975){

drops[i]=0;

}

drops[i]++;

}

}

setInterval(draw,35);

window.onresize=function(){

canvas.width=window.innerWidth;

canvas.height=window.innerHeight;

}

</script>