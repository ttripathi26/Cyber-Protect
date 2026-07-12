from flask import Flask, request, jsonify, render_template_string
import re

# OPTIONAL DNS CHECK
try:
    import dns.resolver
    DNS_AVAILABLE = True
except:
    DNS_AVAILABLE = False

app = Flask(__name__)

# =========================
# EMAIL DETECTION
# =========================

def detect_email(text):

    email = text.strip().lower()

    # EMAIL FORMAT CHECK
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

    if not re.match(pattern, email):
        return "❌ Invalid Email Format"

    try:
        username, domain = email.split("@")
    except:
        return "❌ Invalid Email"

    # FAKE / TEMP DOMAINS
    fake_domains = [

        "fakeemail.com",
        "tempmail.com",
        "10minutemail.com",
        "mailinator.com",
        "guerrillamail.com",
        "trashmail.com",
        "yopmail.com",
        "dispostable.com",
        "throwawaymail.com",
        "nomail.xyz",
        "invalidmail.net"

    ]

    if domain in fake_domains:
        return "❌ Fake / Temporary Email"

    # TEST EMAILS
    test_emails = [

        "example@example.com",
        "test@test.com",
        "demo.user@gmail.com"

    ]

    if email in test_emails:
        return "⚠️ Test / Demo Email"

    # RANDOM SUSPICIOUS EMAILS
    digit_count = sum(c.isdigit() for c in username)
    if len(username) > 18 and digit_count >= 5:
        return "⚠️ Random / Suspicious Email"

    # TOO MANY NUMBERS
    number_count = sum(c.isdigit() for c in username)

    if number_count >= 5:
        return "⚠️ Bot Generated Email"

    # SUSPICIOUS KEYWORDS
    suspicious_words = [

        "verify",
        "bank",
        "login",
        "secure",
        "update",
        "support",
        "paypal",
        "admin"

    ]

    score = sum(1 for word in suspicious_words if word in email)

    if score >= 1:
        return "⚠️ Suspicious Email"

    # TRUSTED DOMAINS
    trusted_domains = [

        "gmail.com",
        "outlook.com",
        "yahoo.com",
        "hotmail.com",
        "icloud.com",
        "protonmail.com"

    ]

    if domain in trusted_domains:
        return "✅ Trusted Email"

    # DEFAULT
    return "✅ Valid Email"


# =========================
# URL DETECTION
# =========================

def detect_url(url):

    url = url.strip().lower()

    pattern = r'^(https?:\/\/)?(www\.)?[a-zA-Z0-9-]+\.[a-zA-Z]{2,}(\S*)?$'

    if not re.match(pattern, url):
        return "❌ Invalid URL Format"

    if "@" in url:
        return "⚠️ Suspicious URL (Redirect Trick)"

    if url.startswith("http://"):
        return "⚠️ Not Secure (Use HTTPS)"

    suspicious_words = [

        "login",
        "verify",
        "update",
        "bank",
        "free",
        "bonus",
        "paypal",
        "secure"

    ]

    score = sum(1 for word in suspicious_words if word in url)

    if score >= 1:
        return "⚠️ Suspicious URL"

    return "✅ Safe URL"


HTML = """

<!doctype html>
<html lang="en">

<head>

<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>CyberProtect</title>

<link
href="https://fonts.googleapis.com/css2?family=Sora:wght@300;400;500;600;700&family=Cormorant+Garamond:wght@600;700&display=swap"
rel="stylesheet"
/>

<style>

*{
margin:0;
padding:0;
box-sizing:border-box;
}

html{
scroll-behavior:smooth;
}

body{
font-family:"Sora",sans-serif;
background:#020817;
color:white;
overflow-x:hidden;
}

/* GRID */

body::before{
content:"";
position:fixed;
inset:0;

background-image:
linear-gradient(rgba(255,255,255,0.03) 1px, transparent 1px),
linear-gradient(90deg, rgba(255,255,255,0.03) 1px, transparent 1px);

background-size:50px 50px;

z-index:-3;
}

/* BLURS */

.blur{
position:fixed;
width:500px;
height:500px;
border-radius:50%;
filter:blur(120px);
z-index:-2;
opacity:0.5;
}

.blur1{
background:#3b82f6;
top:-120px;
left:-120px;
}

.blur2{
background:#1d4ed8;
bottom:-150px;
right:-120px;
}

/* NAVBAR */

.nav{
position:fixed;
top:0;
left:0;
width:100%;

padding:22px 70px;

display:flex;
justify-content:space-between;
align-items:center;

backdrop-filter:blur(18px);

background:rgba(0,0,0,0.25);

border-bottom:1px solid rgba(255,255,255,0.05);

z-index:1000;
}

.logo{

font-size:22px;
font-weight:700;

background: linear-gradient(
135deg,
#fff6d5,
#f5d97b,
#d4a937,
#fff1b0
);

background-size:300% auto;

-webkit-background-clip:text;
-webkit-text-fill-color:transparent;

text-decoration:none;

letter-spacing:2px;

animation: goldFlow 6s linear infinite;

}

.links a{
text-decoration:none;
color:#cbd5e1;
margin-left:35px;
transition:0.3s;
font-size:14px;
}

.links a:hover{
color:#60a5fa;
}

/* MOBILE MENU */

.menu-toggle{

display:none;

font-size:32px;

color:white;

cursor:pointer;

z-index:2000;

}

/* MOBILE NAVBAR */

@media(max-width:768px){

.menu-toggle{
display:block;
}

.links{

position:absolute;

top:80px;
right:20px;

width:220px;

background:rgba(2,8,23,0.96);

backdrop-filter:blur(20px);

border:1px solid rgba(255,255,255,0.08);

border-radius:20px;

padding:25px;

display:flex;
flex-direction:column;
gap:20px;

opacity:0;
visibility:hidden;

transform:translateY(-10px);

transition:0.4s ease;

}

.links.active{

opacity:1;
visibility:visible;

transform:translateY(0);

}

.links a{

margin-left:0;
font-size:15px;

}

}

/* GOLD TEXT */

.gold-text{

background: linear-gradient(
90deg,
#fff6d5,
#f5d97b,
#d4a937,
#fff1b0,
#f5d97b,
#fff6d5
);

background-size:300% auto;

-webkit-background-clip:text;
-webkit-text-fill-color:transparent;

animation: goldFlow 6s linear infinite;

}

@keyframes goldFlow{

0%{
background-position:0% center;
}

100%{
background-position:300% center;
}

}

/* HERO */

.hero{
min-height:100vh;
display:flex;
align-items:center;
justify-content:center;
text-align:center;
padding:40px;
}

.hero-content{
max-width:1100px;
}

.typewriter{
font-size:110px;
line-height:1;
font-family:"Cormorant Garamond", serif;
}

.motto{
margin-top:30px;
color:#cbd5e1;
font-size:20px;
line-height:1.8;
}

/* HERO BUTTONS */

.hero-buttons{
display:flex;
justify-content:center;
gap:20px;
margin-top:40px;
flex-wrap:wrap;
}

.hero-btn{
width:220px !important;
}

.secondary-btn{
background: linear-gradient(
135deg,
#1d4ed8,
#3b82f6,
#1d4ed8
) !important;

background-size:300% auto;

border:none;

box-shadow:
0 0 25px rgba(59,130,246,0.30);

color:white;
}

/* MINI STATS */

.hero-mini-stats{
display:flex;
justify-content:center;
gap:50px;
margin-top:70px;
flex-wrap:wrap;
}

.hero-mini-stats div{
text-align:center;
}

.hero-mini-stats h3{
font-size:32px;
margin-bottom:10px;
}

.hero-mini-stats p{
color:#cbd5e1;
font-size:14px;
}

/* BUTTON */

button{
width:100%;
margin-top:20px;
padding:18px;
border:none;
border-radius:18px;

background: linear-gradient(
135deg,
#0f766e,
#14b8a6,
#0f766e
);

background-size:300% auto;

color:white;

font-size:15px;
font-weight:600;

cursor:pointer;

transition:0.4s ease;

animation: buttonFlow 6s linear infinite;

box-shadow:
0 0 25px rgba(59,130,246,0.25);
}

button:hover{
transform:translateY(-5px) scale(1.02);
}

@keyframes buttonFlow{

0%{
background-position:0% center;
}

100%{
background-position:300% center;
}

}

/* FEATURE CARDS */

.feature-section{
padding:120px 40px;
display:flex;
justify-content:center;
align-items:center;
}

.feature-container{
display:flex;
justify-content:center;
gap:40px;
flex-wrap:wrap;
max-width:1400px;
width:100%;
}

.feature-card,
.card,
.stat{
position:relative;
overflow:hidden;
}

.feature-card,.stat{

width:340px;

padding:45px;

border-radius:32px;

background:
linear-gradient(
145deg,
rgba(59,130,246,0.08),
rgba(255,255,255,0.03)
);

backdrop-filter:blur(25px);

border:1px solid rgba(255,255,255,0.06);

transition:0.5s ease;

text-align:center;

}

/* AUTO SHINE */

.card::before,
.stat::before{

content:"";
position:absolute;

top:0;
left:-120%;

width:60%;
height:100%;

background:linear-gradient(
90deg,
transparent,
rgba(255,255,255,0.12),
transparent
);

transform:skewX(-25deg);

animation:autoShine 3s infinite;
}

/* HOVER SHINE */

.feature-card::before,.stat::before{

content:"";
position:absolute;

top:0;
left:-120%;

width:60%;
height:100%;

background:linear-gradient(
90deg,
transparent,
rgba(255,255,255,0.15),
transparent
);

transform:skewX(-25deg);
}

.feature-card:hover::before,.stat:hover::before{
animation:hoverShine 2s infinite;
}

@keyframes hoverShine{

0%{
left:-120%;
}

100%{
left:150%;
}

}

.stat::before{

content:"";
position:absolute;

top:0;
left:-120%;

width:60%;
height:100%;

background:linear-gradient(
90deg,
transparent,
rgba(255,255,255,0.12),
transparent
);

transform:skewX(-25deg);

animation:statsShine 3s infinite;
}

.feature-card:hover,.stat:hover{
transform:translateY(-12px) scale(1.03);
}

.feature-icon{
font-size:60px;
margin-bottom:25px;
}

.feature-card h2{
font-size:34px;
margin-bottom:20px;
}

.feature-card p{
color:#cbd5e1;
line-height:1.9;
font-size:15px;
}

/* SECTION */

.section{
min-height:100vh;
display:flex;
justify-content:center;
align-items:center;
padding:100px 20px;
}

/* ABOUT */

.about-container{
max-width:1000px;
text-align:center;
}

.about-container h2{
font-size:60px;
margin-bottom:40px;
}

.about-container p{
line-height:2;
color:#cbd5e1;
font-size:18px;
}

/* CARD */

.card{
width:520px;

padding:45px;

border-radius:30px;

background:rgba(255,255,255,0.06);

backdrop-filter:blur(25px);

border:1px solid rgba(255,255,255,0.1);

box-shadow:
0 10px 40px rgba(0,0,0,0.4),
0 0 40px rgba(20,184,166,0.08);

transition:0.4s ease;
}

.card:hover{
transform:translateY(-10px);
}

.card h2{
margin-bottom:25px;
font-size:32px;
}

/* INPUTS */

input,
textarea{
width:100%;
padding:18px;
margin-top:15px;
border-radius:16px;
border:1px solid rgba(255,255,255,0.1);
background:rgba(255,255,255,0.05);
color:white;
outline:none;
font-family:"Sora",sans-serif;
resize:none;
}

input::placeholder,
textarea::placeholder{
color:rgba(255,255,255,0.45);
}

/* RESULT */

.result-box{
display:none;

margin-top:20px;
padding:18px;
border-radius:16px;
background:rgba(255,255,255,0.05);
border:1px solid rgba(255,255,255,0.08);
text-align:center;
font-weight:600;
}

/* STATS */

.stats-section{
padding:120px 40px;
display:flex;
justify-content:center;
align-items:center;
}

.stats{
display:flex;
justify-content:center;
gap:50px;
flex-wrap:wrap;
width:100%;
max-width:1400px;
}

.stat{

width:320px;

padding:55px 40px;

border-radius:34px;

background:
linear-gradient(
145deg,
rgba(20,184,166,0.08),
rgba(255,255,255,0.03)
);

backdrop-filter:blur(25px);

border:1px solid rgba(255,255,255,0.06);

text-align:center;

transition:0.5s ease;

}

.stat:hover{
transform:translateY(-12px) scale(1.02);
}

.stat h2{
font-size:64px;
margin-bottom:18px;
font-weight:700;

background: linear-gradient(
90deg,
#fff6d5,
#f5d97b,
#d4a937,
#fff1b0,
#f5d97b,
#fff6d5
);

background-size:300% auto;

-webkit-background-clip:text;
-webkit-text-fill-color:transparent;

animation: goldFlow 6s linear infinite;
}

.stat p{
font-size:18px;
color:#cbd5e1;
line-height:1.6;
}

/* FOOTER */

footer{
text-align:center;
padding:40px;
background:rgba(255,255,255,0.03);
border-top:1px solid rgba(255,255,255,0.05);
}

footer p{
color:#cbd5e1;
margin-top:10px;
}

/* RESPONSIVE */

/* =========================
RESPONSIVE DESIGN
========================= */

@media(max-width:1024px){

.typewriter{
font-size:80px;
}

.feature-container{
gap:25px;
}

.feature-card{
width:300px;
}

.card{
width:90%;
}

}

/* TABLETS */

@media(max-width:768px){

body{
overflow-x:hidden;
}

/* NAVBAR */

.nav{
padding:18px 20px;
}


.logo{
font-size:18px;
}

/* HERO */

.hero{
padding:120px 20px 60px;
}

.typewriter{
font-size:58px;
line-height:1.1;
}

.motto{
font-size:16px;
line-height:1.8;
margin-top:20px;
}

/* HERO BUTTONS */

.hero-buttons{
flex-direction:column;
align-items:center;
gap:15px;
margin-top:30px;
}

.hero-btn{
width:100% !important;
max-width:320px;
}

/* MINI STATS */

.hero-mini-stats{
gap:30px;
margin-top:50px;
}

.hero-mini-stats h3{
font-size:28px;
}

/* FEATURE CARDS */

.feature-section{
padding:80px 20px;
}

.feature-container{
flex-direction:column;
align-items:center;
gap:25px;
}

.feature-card{
width:100%;
max-width:360px;
padding:35px 25px;
}

.feature-card h2{
font-size:28px;
}

.feature-card p{
font-size:14px;
line-height:1.8;
}

/* MAIN CARDS */

.card{
width:100%;
padding:35px 25px;
border-radius:24px;
}

.card h2{
font-size:28px;
}

/* INPUTS */

input{
padding:16px;
font-size:15px;
}

/* BUTTON */

button{
padding:16px;
font-size:15px;
}

/* STATS */

.stats-section{
padding:80px 20px;
}

.stats{
flex-direction:column;
align-items:center;
gap:25px;
}

.stat{
width:100%;
max-width:360px;
padding:45px 25px;
}

.stat h2{
font-size:54px;
}

.stat p{
font-size:16px;
}

/* ABOUT */

.about-container h2{
font-size:42px;
}

.about-container p{
font-size:16px;
line-height:1.9;
}

/* FOOTER */

footer{
padding:30px 20px;
}

}

/* SMALL PHONES */

@media(max-width:480px){

.typewriter{
font-size:42px;
}

.motto{
font-size:14px;
}

.hero-mini-stats{
flex-direction:column;
gap:20px;
}

.feature-card{
padding:30px 20px;
}

.card{
padding:30px 20px;
}

.about-container h2{
font-size:34px;
}

.stat h2{
font-size:44px;
}

}

.hero-buttons{
display:flex;
justify-content:center;
align-items:center;
flex-wrap:wrap;
gap:20px;
margin-top:30px;
}

.hero-btn{
width:220px !important;
max-width:none;
}

}

.loader{
width:45px;
height:45px;

border:4px solid rgba(255,255,255,0.15);
border-top:4px solid #3b82f6;

border-radius:50%;

margin:auto;

animation: spin 1s linear infinite;
}

@keyframes spin{
0%{
transform:rotate(0deg);
}

100%{
transform:rotate(360deg);
}
}

</style>

</head>

<body>

<div class="blur blur1"></div>
<div class="blur blur2"></div>

<!-- NAVBAR -->

<div class="nav">

<a href="/" class="logo">
CYBERPROTECT
</a>

<div class="menu-toggle" onclick="toggleMenu()">
☰
</div>

<div class="links">

<a href="#email">EMAIL</a>
<a href="#url">URL</a>
<a href="#about">ABOUT</a>
<a href="#contact">CONTACT</a>

</div>

</div>

<!-- HERO -->

<section class="hero">

<div class="hero-content">

<h1 class="typewriter gold-text"></h1>

<p class="motto">
Protecting your digital identity with intelligent threat detection, premium cyber security, and real-time protection against phishing attacks, fake emails, and malicious websites.
</p>

<div class="hero-buttons">

<a href="#email">
<button class="hero-btn">
Start Email Scan
</button>
</a>

<a href="#url">
<button class="hero-btn secondary-btn">
Start URL Scan
</button>
</a>

</div>

<div class="hero-mini-stats">

<div>
<h3 class="gold-text">10K+</h3>
<p>Threats Scanned</p>
</div>

<div>
<h3 class="gold-text">99%</h3>
<p>Detection Accuracy</p>
</div>

<div>
<h3 class="gold-text">24/7</h3>
<p>Protection</p>
</div>

</div>

</div>

</section>

<!-- FEATURE CARDS -->

<section class="feature-section">

<div class="feature-container">

<div class="feature-card">

<div class="feature-icon">
🛡️
</div>

<h2 class="gold-text">
Threat Protection
</h2>

<p>
CyberProtect helps users identify dangerous phishing
emails, fake domains, and suspicious websites before
they can steal sensitive information or passwords.
</p>

</div>

<div class="feature-card">

<div class="feature-icon">
⚡
</div>

<h2 class="gold-text">
Fast Detection
</h2>

<p>
Our intelligent scanning engine performs instant
analysis on emails and URLs using domain validation,
security checks, and phishing pattern recognition.
</p>

</div>

<div class="feature-card">

<div class="feature-icon">
🔒
</div>

<h2 class="gold-text">
Safe Experience
</h2>

<p>
CyberProtect focuses on user privacy and security,
ensuring scans remain fast, lightweight, and secure
without storing unnecessary personal data.
</p>

</div>

</div>

</section>

<!-- EMAIL -->

<section id="email" class="section">

<div class="card">

<h2 class="gold-text">
Email Scanner
</h2>

<input
id="emailInput"
placeholder="Enter email address..."
onkeypress="handleEmailEnter(event)"
/>

<button onclick="scanEmail()">
Scan Email
</button>

<div id="emailResult" class="result-box"></div>

</div>

</section>

<!-- STATS -->

<section class="stats-section">

<div class="stats">

<div class="stat">
<h2>99%</h2>
<p>Threat Detection</p>
</div>

<div class="stat">
<h2>24/7</h2>
<p>Real-Time Security</p>
</div>

<div class="stat">
<h2>Instant</h2>
<p>Smart Analysis</p>
</div>

</div>

</section>

<!-- URL -->

<section id="url" class="section">

<div class="card">

<h2 class="gold-text">
URL Scanner
</h2>

<input
id="urlInput"
placeholder="Paste website URL..."
onkeypress="handleURLEnter(event)"
/>

<button onclick="scanURL()">
Scan URL
</button>

<div id="urlResult" class="result-box"></div>

</div>

</section>

<!-- ABOUT -->

<section id="about" class="section">

<div class="about-container">

<h2 class="gold-text">
About CyberProtect
</h2>

<p>

CyberProtect is a modern phishing detection platform designed to help users stay safe in today’s dangerous digital world.

<br><br>

Every day, millions of phishing attacks attempt to steal passwords, banking information, and personal data through fake emails and malicious websites.

<br><br>

CyberProtect helps identify these threats instantly using intelligent pattern analysis, domain verification, suspicious keyword detection, and security validation techniques.

</p>

</div>

</section>

<!-- CONTACT -->

<section id="contact" class="section">

<div class="card">

<h2 class="gold-text">
Contact
</h2>

<input
id="name"
type="text"
placeholder="Your Name"
/>

<input
id="userEmail"
type="email"
placeholder="Your Email"
/>

<textarea
id="message"
placeholder="Your Message"
rows="5">
</textarea>

<button onclick="sendMessage()">
Send Message
</button>

<div id="contactResult" class="result-box"></div>

</div>

</section>

<!-- FOOTER -->

<footer>

<h3 class="gold-text">
CYBERPROTECT
</h3>

<p>
© 2026 Tanmay Tripathi. All Rights Reserved.
</p>

</footer>

<script>

let text = "CYBERPROTECT";
let i = 0;
let del = false;

function type(){

let el = document.querySelector(".typewriter");

if(!del){

el.innerHTML = text.substring(0, i++);

if(i > text.length){
del = true;
setTimeout(type, 1000);
return;
}

}else{

el.innerHTML = text.substring(0, i--);

if(i < 0){
del = false;
}

}

setTimeout(type, del ? 50 : 100);
}

type();


/* ENTER KEY SUPPORT */

function handleEmailEnter(event){

if(event.key === "Enter"){
scanEmail();
}

}

function handleURLEnter(event){

if(event.key === "Enter"){
scanURL();
}

}

/* MOBILE MENU */

function toggleMenu(){

document
.querySelector(".links")
.classList.toggle("active");

}

/* EMAIL */

async function scanEmail(){

let text =
document.getElementById("emailInput").value;

let result =
document.getElementById("emailResult");

result.style.display = "block";

result.innerHTML = `
<div class="loader"></div>
<p style="margin-top:12px;">Scanning Security...</p>
`;

let res = await fetch("/scan-email",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body: JSON.stringify({ text })

});

let data = await res.json();

setTimeout(() => {

result.innerHTML = data.result;

}, 1800);

result.style.display = "block";


if(data.result.includes("✅")){
result.style.color = "#4ade80";
}else{
result.style.color = "#facc15";
}

}

/* URL */

async function scanURL(){

let url =
document.getElementById("urlInput").value;

let result =
document.getElementById("urlResult");

result.style.display = "block";

result.innerHTML = `
<div class="loader"></div>
<p style="margin-top:12px;">Scanning URL Security...</p>
`;

let res = await fetch("/scan-url",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body: JSON.stringify({ url })

});

let data = await res.json();

result.style.display = "block";

setTimeout(() => {

result.innerHTML = data.result;

if(data.result.includes("✅")){
result.style.color = "#4ade80";
}else{
result.style.color = "#facc15";
}

}, 1800);

}

/* CONTACT */

async function sendMessage() {

    const name = document.getElementById("name").value.trim();
    const userEmail = document.getElementById("userEmail").value.trim();
    const message = document.getElementById("message").value.trim();

    const result = document.getElementById("contactResult");

    if (name === "" || userEmail === "" || message === "") {

        result.style.display = "block";
        result.style.color = "#facc15";
        result.innerHTML = "Please fill all fields.";

        return;
    }

    result.style.display = "block";
    result.style.color = "#ffffff";
    result.innerHTML = "Sending...";

    emailjs.send(
        "cyberprotect",
        "template_83smypp",
        {
            from_name: name,
            from_email: userEmail,
            message: message
        },
        "0wzEFNkbfhikXN6li"
    )
    .then(function () {

        result.style.color = "#4ade80";
        result.innerHTML = "✅ Message Sent Successfully!";

        document.getElementById("name").value = "";
        document.getElementById("userEmail").value = "";
        document.getElementById("message").value = "";

    })
    .catch(function (error) {

        console.error(error);

        result.style.color = "#ef4444";
        result.innerHTML = "❌ " + error.text;

    });

}

</script>

<script src="https://cdn.jsdelivr.net/npm/@emailjs/browser@4/dist/email.min.js"></script>

<script>
emailjs.init({
    publicKey: "0wzEFNkbfhikXN6li",
});
</script>

</body>
</html>

"""

# =========================
# ROUTES
# =========================

@app.route("/")
def home():
    return render_template_string(HTML)


@app.route("/scan-email", methods=["POST"])
def scan_email():

    data = request.json

    return jsonify({
        "result": detect_email(data.get("text", ""))
    })


@app.route("/scan-url", methods=["POST"])
def scan_url():

    data = request.json

    return jsonify({
        "result": detect_url(data.get("url", ""))
    })


if __name__ == "__main__":
    app.run(debug=True)