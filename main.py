from fastapi import FastAPI
from fastapi.responses import HTMLResponse, RedirectResponse

app = FastAPI(title="Inlayo")


@app.get("/")
def root():
    html_content = """
<!DOCTYPE html>
<html>
<head>
<title>Inlayo</title>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">

<style>
@import url('https://fonts.googleapis.com/css2?family=Sniglet:wght@400;800&display=swap');

@keyframes bgMove {
0% {background-position:0% 50%}
50% {background-position:100% 50%}
100% {background-position:0% 50%}
}

@keyframes glowPulse {
0% {opacity:.4}
50% {opacity:.8}
100% {opacity:.4}
}

html, body {
margin:0;
height:100%;
overflow-x:hidden;
overflow-y:auto;
}

body {
height:100dvh;
display:flex;
flex-direction:column;
align-items:center;
justify-content:center;

font-family: "Sniglet", system-ui;
font-weight: 400;
font-style: normal;

color:white;

background: linear-gradient(-45deg,#2b2d42,#3a3d5c,#3f3a57,#2f3f46);
background-size:300% 300%;
animation:bgMove 16s ease infinite;
}

body::before,
body::after{
content:"";
position:fixed;
width:420px;
height:420px;
border-radius:50%;
filter:blur(120px);
z-index:-1;
animation:glowPulse 6s ease-in-out infinite;
}

body::before{
background:#a78bfa;
top:-120px;
left:-120px;
}

body::after{
background:#7dd3fc;
bottom:-120px;
right:-120px;
}

.card {

width:75vw;
max-width:380px;

padding:38px 28px;

display:flex;
flex-direction:column;
align-items:center;

background: rgba(40,40,55,0.75);
backdrop-filter: blur(16px);

border-radius:18px;

box-shadow:
0 0 30px rgba(180,160,255,0.15),
0 10px 40px rgba(0,0,0,0.45);

box-sizing:border-box;
}

h1 {
margin-bottom:22px;
font-size:22px;
font-weight:500;
text-align:center;
}

a {

display:flex;
align-items:center;
justify-content:center;

width:100%;

margin:10px 0;
padding:13px;

border-radius:10px;

text-decoration:none;

color:#f0f0f0;

background:rgba(255,255,255,0.08);

transition: all .25s ease;

box-sizing:border-box;
}

.osu:hover{
box-shadow:
0 0 18px rgba(255,102,170,.9),
0 0 28px rgba(255,102,170,.6);
}

.skins:hover{
box-shadow:
0 0 18px rgba(255,255,255,.9),
0 0 28px rgba(255,255,255,.6);
}

.twitter:hover{
box-shadow:
0 0 18px rgba(29,161,242,.9),
0 0 28px rgba(29,161,242,.6);
}

.twitch:hover{
box-shadow:
0 0 18px rgba(145,70,255,.9),
0 0 28px rgba(145,70,255,.6);
}

.youtube:hover{
box-shadow:
0 0 18px rgba(255,0,0,.9),
0 0 28px rgba(255,0,0,.6);
}

.github:hover{
box-shadow:
0 0 18px rgba(255,255,255,.9),
0 0 28px rgba(255,255,255,.6);
}

.mutualify:hover{
box-shadow:
0 0 18px rgba(120,255,200,.9),
0 0 28px rgba(120,255,200,.6);
}

.Inlayo-osu:hover{
box-shadow:
0 0 18px rgba(88,101,242,.9),
0 0 28px rgba(88,101,242,.6);
}

.card {
width:min(92vw, 620px);
padding:34px 22px 24px;
background:rgba(15, 18, 35, .58);
border:1px solid rgba(255,255,255,.14);
border-radius:28px;
box-shadow:0 24px 70px rgba(0,0,0,.35);
}

.profile {
display:flex;
flex-direction:column;
align-items:center;
margin-bottom:18px;
}

.avatar {
display:block;
width:76px;
height:76px;
margin-bottom:14px;
border:3px solid rgba(255,255,255,.85);
border-radius:50%;
object-fit:cover;
background:linear-gradient(135deg,#a78bfa,#7dd3fc);
box-shadow:0 8px 24px rgba(125,211,252,.28);
}

h1 {
margin:0;
font-size:25px;
font-weight:400;
letter-spacing:.01em;
}

.handle {
margin-top:5px;
color:rgba(255,255,255,.72);
font-size:14px;
}

.bio {
margin:12px 0 0;
color:rgba(255,255,255,.86);
font-size:14px;
text-align:center;
}

.links {
width:100%;
}

.links a {
position:relative;
justify-content:flex-start;
min-height:54px;
margin:10px 0;
padding:14px 52px 14px 18px;
border:1px solid rgba(255,255,255,.14);
border-radius:16px;
background:rgba(255,255,255,.1);
font-size:15px;
font-weight:400;
transition:transform .2s ease, background .2s ease, box-shadow .2s ease;
}

.links a:hover {
transform:translateY(-2px) scale(1.01);
background:rgba(255,255,255,.18);
}

.link-icon {
display:grid;
place-items:center;
width:28px;
height:28px;
margin-right:12px;
padding:5px;
box-sizing:border-box;
border-radius:9px;
background:rgba(255,255,255,.13);
object-fit:contain;
font-size:15px;
}

.link-arrow {
position:absolute;
right:18px;
color:rgba(255,255,255,.58);
font-size:20px;
font-weight:400;
}

.footer{
margin-top:18px;
font-size:13px;
color:rgba(255,255,255,.5);
}

@media (max-width:480px){

.card{
padding:28px 20px;
}

h1{
font-size:22px;
}

a{
font-size:14px;
}

}

</style>
</head>

<body>

<main class="card">

<section class="profile">
<img class="avatar" src="https://a.inlayo.com/3" alt="Inlayo profile image">
<h1>Inlayo</h1>
<p class="bio">osu! player</p>
</section>

<nav class="links" aria-label="Inlayo links">
<a class="osu" href="/osu" target="_blank" rel="noopener"><img class="link-icon" src="https://www.google.com/s2/favicons?domain=osu.ppy.sh&amp;sz=64" alt="">osu! profile<span class="link-arrow">›</span></a>
<a class="skins" href="/skins" target="_blank" rel="noopener"><img class="link-icon" src="https://www.google.com/s2/favicons?domain=github.com&amp;sz=64" alt="">my skins<span class="link-arrow">›</span></a>
<a class="twitter" href="/tw" target="_blank" rel="noopener"><img class="link-icon" src="https://www.google.com/s2/favicons?domain=twitter.com&amp;sz=64" alt="">twitter / X<span class="link-arrow">›</span></a>
<a class="twitch" href="/ttv" target="_blank" rel="noopener"><img class="link-icon" src="https://www.google.com/s2/favicons?domain=twitch.tv&amp;sz=64" alt="">twitch<span class="link-arrow">›</span></a>
<a class="youtube" href="/yt" target="_blank" rel="noopener"><img class="link-icon" src="https://www.google.com/s2/favicons?domain=youtube.com&amp;sz=64" alt="">youtube<span class="link-arrow">›</span></a>
<a class="github" href="/gh" target="_blank" rel="noopener"><img class="link-icon" src="https://www.google.com/s2/favicons?domain=github.com&amp;sz=64" alt="">github<span class="link-arrow">›</span></a>
<a class="mutualify" href="/mutualify" target="_blank" rel="noopener"><img class="link-icon" src="https://www.google.com/s2/favicons?domain=mutualify.stanr.info&amp;sz=64" alt="">mutualify<span class="link-arrow">›</span></a>
<a class="Inlayo-osu" href="/Inlayo" target="_blank" rel="noopener"><img class="link-icon" src="https://www.google.com/s2/favicons?domain=osu.inlayo.com&amp;sz=64" alt="">Inlayo's osu! private server<span class="link-arrow">›</span></a>
</nav>

</main>

<div class="footer">
© 2025~2026 Inlayo
</div>

</body>
</html>
"""
    return HTMLResponse(content=html_content)


@app.get("/skin")
@app.get("/skins")
def redirect_to_skins():
    return RedirectResponse(
        url="https://github.com/Inlayo/Inlayo-skins",
        status_code=302,
    )


@app.get("/tw")
@app.get("/twitter")
def redirect_to_twitter():
    return RedirectResponse(
        url="https://twitter.com/Inlayo123",
        status_code=302,
    )


@app.get("/yt")
@app.get("/youtube")
def redirect_to_youtube():
    return RedirectResponse(
        url="https://youtube.com/@Inlayo123",
        status_code=302,
    )


@app.get("/gh")
@app.get("/github")
def redirect_to_github():
    return RedirectResponse(
        url="https://github.com/Inlayo",
        status_code=302,
    )


@app.get("/osu")
def redirect_to_osu():
    return RedirectResponse(
        url="https://osu.ppy.sh/users/27692994",
        status_code=302,
    )


@app.get("/ttv")
@app.get("/twitch")
def redirect_to_twitch():
    return RedirectResponse(
        url="https://twitch.tv/Inlayo",
        status_code=302,
    )


@app.get("/mutualify")
def redirect_to_mutualify():
    return RedirectResponse(
        url="https://mutualify.stanr.info/users/27692994",
        status_code=302,
    )


@app.get("/Inlayo")
def redirect_to_inlayo_osu():
    return RedirectResponse(
        url="https://osu.inlayo.com",
        status_code=302,
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
