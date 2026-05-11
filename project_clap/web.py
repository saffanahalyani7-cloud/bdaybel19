from flask import Flask, render_template_string

app = Flask(__name__)

html = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Happy Birthday Bela</title>

<style>

.btn-group{
    display:flex;
    justify-content:center;
    gap:15px;
    margin-top:25px;
}

 html, body{
    width:100%;
    height:100%;
    margin:0;
    padding:0;
}
.snoopy-book{
    opacity:0;
    transform:scale(0.2);
    transition: all 1.5s ease; /* ⬅️ ini yang bikin pop-up lebih lama */
}

.snoopy-book.show{
    opacity:1;
    transform:scale(1);
    animation:bounce 4.0s infinite; /* ⬅️ bounce lebih lambat */
}

.page.active{
    pointer-events:auto;
    opacity:1;
    transform:scale(1);
}

.page.hidden{
    pointer-events:none;
    opacity:0;
}

.page{
    pointer-events:auto !important;
}

.hidden{
    pointer-events:none !important;
}

.overlay{
    pointer-events:none !important;
}

.overlay.active{
    pointer-events:none !important;
}

/* ================= SLIDE TRANSITION ================= */

.page{
    width:100%;
    height:100vh;
    display:flex;
    justify-content:center;
    align-items:center;
    position:absolute;

    opacity:0;
    transform:scale(0.95) translateY(20px);
    pointer-events:none;

    transition: all 0.8s ease;
}

/* halaman aktif */
.page.active{
    opacity:1;
    transform:scale(1) translateY(0);
    pointer-events:auto;
}

/* keluar animasi */
.page.exit{
    opacity:0;
    transform:scale(1.05) translateY(-30px);
}

/* ================= SURAT MUNCUL SMOOTH ================= */

.message{
    opacity:0;
    transform:scale(0.6) translateY(40px);
    filter:blur(10px);
    pointer-events:none;
}

/* saat aktif */
.message.show{
    animation:letterPop 0.9s ease forwards;
    pointer-events:auto;
}

@keyframes letterPop{
    0%{
        opacity:0;
        transform:scale(0.6) translateY(50px);
        filter:blur(12px);
    }
    60%{
        opacity:1;
        transform:scale(1.05) translateY(-5px);
        filter:blur(0);
    }
    100%{
        opacity:1;
        transform:scale(1) translateY(0);
        filter:blur(0);
    }
}

/* ================= LOVE RAIN BACKGROUND (BARU TAMBAHAN) ================= */
.love-rain{
    position:fixed;
    top:-50px;
    font-size:22px;
    color:#ff4f8b;
    animation:fall linear infinite;
    z-index:0;
    pointer-events:none;
}

@keyframes fall{
    to{
        transform:translateY(110vh);
        opacity:0;
    }
}

/* ================= BUTTON FIX (PINK BALIK) ================= */
button{
    margin-top:25px;
    padding:14px 35px;
    border:none;
    border-radius:40px;
    background:#d63384;
    color:white;
    font-size:16px;
    cursor:pointer;
    transition:0.3s;
    box-shadow:0 6px 15px rgba(214,51,132,0.25);
}

button:hover{
    transform:scale(1.05);
    background:#bf1f6f;
}

/* ================= SNOOPY LOVE 4 SUDUT ================= */

.snoopy-love{
    width:140px;
    position:absolute;
    z-index:50;
    pointer-events:none;
    animation:bounce 2s infinite;
}

.tl{ top:20px; left:20px; }
.tr{ top:20px; right:20px; }
.bl{ bottom:20px; left:20px; }
.br{ bottom:20px; right:20px; }

/* ================= SNOOPY BINGUNG ================= */
.snoopy-bingung{
    position:absolute;
    bottom:20px;
    right:20px;
    width:460px;
    z-index:50;
    pointer-events:none;
}

/* ================= GLOBAL ================= */

*{
    margin:0;
    padding:0;
    box-sizing:border-box;
    font-family:Arial, sans-serif;
}

body{
    overflow:hidden;

    background-image: url("/static/paper.jpg");

    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
}
/* OVERLAY */
.overlay{
    position:fixed;
    top:0;
    left:0;
    width:100%;
    height:100vh;
    background:black;
    opacity:0;
    pointer-events:none;
    transition:0.8s ease;
    z-index:999;
}

.overlay.active{
    opacity:1;
}

/* PAGE */
.page{
    width:100%;
    height:100vh;
    display:flex;
    justify-content:center;
    align-items:center;
    position:absolute;
}

/* HIDDEN */
.hidden{
    opacity:0;
    transform:translateX(80px) scale(0.97);
    pointer-events:none;
}

/* CARD */

.card{
    
    width:750px;

    background:
        linear-gradient(white, #fffaf2),
        repeating-linear-gradient(
            0deg,
            #f3e7d3,
            #f3e7d3 1px,
            transparent 1px,
            transparent 24px
        );

    border:1px solid #e6d3b5;

    padding:60px 70px;

    border-radius:12px;

    text-align:center;
    display:flex;
    flex-direction:column;
    justify-content:center;
    align-items:center;

    box-shadow:0 25px 60px rgba(0,0,0,0.18);

    position:relative;

    font-family:"Georgia", serif;

    transform-origin: top;
    animation: unfoldPaper 1s ease forwards;

    max-height:80vh;
    overflow-y:auto;
    
    font-size:14px;
line-height:1.5;

 overflow-y:auto;
    overflow-x:hidden;
}
.card.img-bg h1{
    text-shadow:0 0 10px rgba(255,255,255,0.8);
}
}
.card p{
    margin:0;
}
.message p{
    text-align:center;
    max-width:600px;
    line-height:1.8;
}

    box-shadow:0 25px 60px rgba(0,0,0,0.18);

    position:relative;

    font-family:"Georgia", serif;

    /* ================= EFEK LIPAT KERTAS ================= */
    transform-origin: top;
    animation: unfoldPaper 1s ease forwards;
}

/* garis margin surat */
.card::before{
    content:"";
    position:absolute;
    top:0;
    left:50px;
    width:2px;
    height:100%;
    background:#e3bcbc;
    opacity:0.6;
}
.card.img-bg{
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    color: white;
    position: relative;
}

/* biar teks tetap kebaca */
.card.img-bg::after{
    content:"";
    position:absolute;
    top:0;
    left:0;
    width:100%;
    height:100%;
    background:rgba(0,0,0,0.35);
    border-radius:12px;
    z-index:0;
}

.card.img-bg *{
    position:relative;
    z-index:1;
}
/* ================= ANIMASI KERTAS DIBUKA ================= */
@keyframes unfoldPaper{
    0%{
        transform: rotateX(-90deg) scale(0.9);
        opacity:0;
        filter:blur(10px);
    }
    60%{
        transform: rotateX(10deg) scale(1.02);
        opacity:1;
        filter:blur(0);
    }
    100%{
        transform: rotateX(0deg) scale(1);
    }
}

/* HEARTS */
.hearts{
    position:absolute;
    width:100%;
    height:100%;
    overflow:hidden;
    top:0;
    left:0;
    pointer-events:none;
}

.heart{
    position:absolute;
    color:#ff4f8b;
    font-size:28px;
    animation:float 6s linear infinite;
}

@keyframes float{
    0%{transform:translateY(100vh); opacity:0;}
    20%{opacity:1;}
    100%{transform:translateY(-120px); opacity:0;}
}

/* SNOOPY */
.snoopy{
    width:220px;
    animation:bounce 2s infinite;
}

.book-snoopy{
    width:180px;
    animation:bounce 2.5s infinite;
}

/* LETTER */
.letter-wrapper{
    display:flex;
    align-items:center;
    gap:35px;
}

.letter{
    width:340px;
    height:260px;
    background:white;
    border-radius:30px;
    display:flex;
    justify-content:center;
    align-items:center;
    flex-direction:column;
    cursor:pointer;
    box-shadow:0 10px 30px rgba(0,0,0,0.15);
    animation:floatLetter 2s infinite;
}

.letter-img{
    width:180px;
}

@keyframes floatLetter{
    0%,100%{transform:translateY(0);}
    50%{transform:translateY(-10px);}
}

/* MESSAGE */
.message{
    animation:fadeIn 1s ease;
}
.message{
    max-height:80vh;
    overflow-y:auto;
    padding:20px;
}

/* ini penting biar card gak “nahan scroll” */
.message .card{
    max-height:none;
    overflow:visible;
}

/* ANIMATION */
@keyframes bounce{
    0%,100%{transform:translateY(0);}
    50%{transform:translateY(-12px);}
}

@keyframes fadeIn{
    from{opacity:0;}
    to{opacity:1;}
}

/* ================= SNOOPY BOOK 4 SUDUT (TAMBAHAN) ================= */

.snoopy-book{
    width:140px;
    position:absolute;
    z-index:60;
    pointer-events:none;

    opacity:0;
    transform:scale(0.5);
    transition:0.6s ease;
}

.book-tl{ top:20px; left:20px; }
.book-tr{ top:20px; right:20px; }
.book-bl{ bottom:20px; left:20px; }
.book-br{ bottom:20px; right:20px; }

.snoopy-book.show{
    opacity:1;
    transform:scale(1);
    animation:bounce 2s infinite;
}
.snoopy-book{
    width:140px;
    position:absolute;
    z-index:60;
    pointer-events:none;

    opacity:0;
    transform:scale(0.3);
    transition:0.6s ease;
}

.snoopy-book.show{
    opacity:1;
    transform:scale(1);
    animation:bounce 2s infinite;
}
/* VINYL GIF */

.vinyl-gif{
    position:absolute;
    left:20px;
    bottom:20px;
    width:140px;
    z-index:5;
    cursor:pointer;

    animation:none;
}

/* saat diklik */
.vinyl-gif.play{
    animation:spinVinyl 3s linear infinite;
}

@keyframes spinVinyl{
    from{
        transform:rotate(0deg);
    }
    to{
        transform:rotate(360deg);
    }
}

.vinyl-text{
    position:absolute;

    left:95px;
    bottom:145px;

    font-size:15px;
    font-weight:bold;
    color:#d63384;

    transform:rotate(-25deg);

    letter-spacing:2px;

    z-index:10;

    pointer-events:none;
}
@keyframes spin{
    from{
        transform:rotate(0deg);
    }

    to{
        transform:rotate(360deg);
    }
}
/* ===== VIDEO NORMAL CINEMATIC ===== */

.video-container{
    position:relative;
    width:900px;
    max-width:90%;
    border-radius:25px;
    overflow:hidden;
    box-shadow:0 20px 50px rgba(0,0,0,0.35);
}

.cinematic-video{
    width:100%;
    height:auto;
    display:block;
    object-fit:cover;
}

/* cinematic bars */
.video-container::before,
.video-container::after{
    content:"";
    position:absolute;
    left:0;
    width:100%;
    height:45px;
    background:black;
    z-index:2;
}

.video-container::before{
    top:0;
}

.video-container::after{
    bottom:0;
}

.close-btn{
    position:absolute;
    bottom:20px;
    left:50%;
    transform:translateX(-50%);
    z-index:5;
}

</style>
</head>

<body>

<audio id="music" loop>
    <source src="/static/music.mp3" type="audio/mp3">
</audio>

<div class="overlay" id="overlay"></div>

<!-- HEARTS (ORIGINAL) -->
<div class="hearts">
    <div class="heart" style="left:10%;">❤</div>
    <div class="heart" style="left:25%;">❤</div>
    <div class="heart" style="left:40%;">❤</div>
    <div class="heart" style="left:55%;">❤</div>
    <div class="heart" style="left:70%;">❤</div>
    <div class="heart" style="left:85%;">❤</div>
</div>

<!-- LOVE RAIN (BARU TAMBAHAN, TIDAK MENGHAPUS APAPUN) -->
<div id="rain"></div>

<!-- PAGE 1 -->
<div class="page active" id="page1">

<img src="/static/vinyl.gif"
     class="vinyl-gif"
     id="vinyl">
     
<div class="vinyl-text">
    CLICK HERE!!
</div>

    <div class="card">

        <img src="/static/peek.gif">

        <h1>Hi Bebee :3</h1>

        <p>I made something simple for your birthday.</p>

        <div class="btn-group">

            <button onclick="nextPage(1,2)">Open</button>

            <button onclick="nextPage(1,4)">Close</button>
            
          
        </div>

    </div>

</div>

<!-- PAGE 2 -->
<div class="page hidden" id="page2">

<img src="/static/snoopybingung.gif" class="snoopy-bingung" id="snoopyBingung">

<!-- SNOOPY BOOK 4 SUDUT (AWALNYA HIDDEN) -->
<img src="/static/booksnoopy.png" class="snoopy-book book-tl" id="bookTL">
<img src="/static/booksnoopy.png" class="snoopy-book book-tr" id="bookTR">
<img src="/static/booksnoopy.png" class="snoopy-book book-bl" id="bookBL">
<img src="/static/booksnoopy.png" class="snoopy-book book-br" id="bookBR">

<div class="letter-wrapper">



    <!-- FIX GAMBAR SURAT (INI YANG KAMU KIRA HILANG) -->
    <div class="letter" id="closedLetter" onclick="openLetter()">
        <img class="letter-img" src="/static/letter.png">
        <h2>Tap to Open</h2>
    </div>

</div>

<div class="message hidden" id="openedMessage">

    <div class="card">
    
<h1>only for ma waipp =^^=</h1>

        
<p>
happy birthdayyy bb<br>

TODAY IS UR BIRTHDAYYYY sooo...  
happy birthday lyvia bella donaaa, my waip, the cutest, prettiest ,moody at times, sayanggku cintakuu<br>

makasih yaa udah hadir sejauh ini,  
thank you for being one of the softest and happiest parts of my life :3 <br>

jujur aku seneng banget bisa kenal kamu sampai sekarang,  
karena somehow kamu selalu bisa bikin hari aku jadi lebih baik even in the smallest way <br>

semoga di umur yang sekarang semua hal baik dateng satu satu ke kamu,  
semoga kamu selalu sehat, bahagia, panjang umur, dan semua wishes kamu bisa pelan pelan tercapaiii <br>

please jangan terlalu keras sama diri sendiri yaa,  
you deserve good things, good people, and a lottt of happiness ^^<br>

dan jangan sering insecureee :(  
because honestly you're already pretty in your own way, lebih dari yang kamu kira malahhh <br>

jadi jangan terlalu dengerin pikiran jahat di kepala kamu sendiri yaa,  
cause sometimes you don't realize how lovable and precious you are for the people around youuu <3 <br>

kalau lagi capek istirahat,  
kalau sedih cerita,  
and remember that you don’t always have to handle everything alonee :(<br>

i'm really proud of you for making it this farrr   
seriously, you did well sayangg.<br>

semoga tahun ini jadi tahun yang lebih indah buat kamu,  
more smiles, more love, more happy moments, and less sadnesss ;> <br>

and lastly...  
thank you for existing in this worlddd <br>
sorryy ya cuman bisa beginii soalnya baru belajar T.T <br>
jangan bosen sama aku yaaa or i'll cry HEHE :p
</p>

        <button onclick="nextPage(2,3)">Next</button>
    </div>
</div>

</div>

<!-- PAGE 3 -->
<div class="page hidden" id="page3">

<img src="/static/snoopylove.gif" class="snoopy-love tl">
<img src="/static/snoopylove.gif" class="snoopy-love tr">
<img src="/static/snoopylove.gif" class="snoopy-love bl">
<img src="/static/snoopylove.gif" class="snoopy-love br">

<div class="card img-bg" style="background-image:url('/static/fotokamu.jpg');">

    <img class="snoopy" src="/static/snoopy.png">
    <h1>Happy 19th dayyy!!</h1>
    <p>Wishing you happiness sayanggg</p>
   <button onclick="nextPage(3,5)">next</button>
</div>

</div>

<!-- PAGE 4 -->
<!-- PAGE 4 -->
<div class="page hidden" id="page4">

    <div class="card">

        <img src="/static/sadgif.gif" style="width:220px; margin-bottom:20px;">

        <h1>ih kok gitu sih....</h1>

        <p>
            i try my best lo... humhp
        </p>

        <button onclick="nextPage(4,1)">Back</button>

    </div>

</div>
<!-- PAGE 5 -->
<div class="page hidden" id="page5">

    <div class="video-container">

        <video autoplay muted loop playsinline class="cinematic-video">
            <source src="/static/video.mp4" type="video/mp4">
        </video>

        <button class="close-btn" onclick="nextPage(5,1)">
            Close
        </button>

    </div>

</div>

<script>

/* PAGE SWITCH */
function nextPage(a,b){

    const current = document.getElementById("page"+a);
    const next = document.getElementById("page"+b);

    // overlay cinematic
    document.getElementById("overlay").classList.add("active");

    // keluarin slide sekarang
    current.classList.remove("active");
    current.classList.add("hidden");

    setTimeout(()=>{

        // munculin slide tujuan
        next.classList.remove("hidden");
        next.classList.add("active");

        document.getElementById("overlay").classList.remove("active");

    },400);
}

/* LETTER */
function openLetter(){

    const letter = document.getElementById("closedLetter");
    const msg = document.getElementById("openedMessage");
    const gif = document.getElementById("snoopyBingung");

    if(gif){
        gif.style.opacity = "0";
    }

    letter.classList.add("opening");

    setTimeout(()=>{

        letter.style.display = "none";

        msg.classList.remove("hidden");
        msg.classList.add("show");

        // ✔️ SURAT DULU MUNCUL

        // ✔️ BOOK DI-DELAY LEBIH LAMA
        setTimeout(()=>{

            document.getElementById("bookTL").classList.add("show");
            document.getElementById("bookTR").classList.add("show");
            document.getElementById("bookBL").classList.add("show");
            document.getElementById("bookBR").classList.add("show");

        }, 400); // bisa kamu naikkan jadi 700–1000 kalau mau lebih slow

    },600);
}
/* LOVE RAIN GENERATOR */
function createLove(){
    const love = document.createElement("div");
    love.classList.add("love-rain");
    love.innerHTML = "❤";

    love.style.left = Math.random()*100 + "vw";
    love.style.animationDuration = (2 + Math.random()*3) + "s";
    love.style.fontSize = (15 + Math.random()*20) + "px";

    document.body.appendChild(love);

    setTimeout(()=>{
        love.remove();
    },5000);
}

setInterval(createLove, 200);

/* RESET GIF */
setInterval(()=>{
    const g=document.getElementById("snoopyBingung");
    if(g) g.src="/static/snoopybingung.gif?"+Date.now();
},3000);

const vinyl = document.getElementById("vinyl");
const music = document.getElementById("music");

let isPlaying = false;

vinyl.addEventListener("click", ()=>{

    if(!isPlaying){

        vinyl.style.animation = "spin 3s linear infinite";

        music.play();

        isPlaying = true;
    }

});

</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html)

if __name__ == "__main__":
    app.run(debug=True)