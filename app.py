from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
<!DOCTYPE html>

<html>

<head>

<title>Jasuke Girls Memory ♡</title>

<style>

body{
    background:linear-gradient(to bottom,#ffb6c1,#ffcce0);
    font-family:Arial;
    text-align:center;
    margin:0;
    padding:30px;
    overflow-x:hidden;
}

h1{
    color:white;
    font-size:65px;
    margin-top:40px;
    text-shadow:0px 0px 15px hotpink;
}

h2{
    color:white;
    font-size:30px;
    line-height:55px;
}

.gallery{
    display:flex;
    justify-content:center;
    flex-wrap:wrap;
    gap:20px;
    margin-top:40px;
}

.gallery img{
    width:250px;
    border-radius:25px;
    box-shadow:0px 0px 20px white;
    transition:0.3s;
}

.gallery img:hover{
    transform:scale(1.05);
}

p{
    color:white;
    font-size:24px;
    line-height:45px;
    margin:50px;
}

.music-btn{
    margin-top:25px;
    padding:15px 35px;
    border:none;
    border-radius:30px;
    background:white;
    color:hotpink;
    font-size:20px;
    cursor:pointer;
    box-shadow:0px 0px 15px white;
    transition:0.3s;
}

.music-btn:hover{
    transform:scale(1.05);
}

.hearts{
    position:fixed;
    width:100%;
    height:100%;
    top:0;
    left:0;
    pointer-events:none;
}

.hearts span{
    position:absolute;
    color:white;
    font-size:35px;
    animation:fall 10s linear infinite;
}

@keyframes fall{

    0%{
        transform:translateY(-100px);
        opacity:1;
    }

    100%{
        transform:translateY(100vh);
        opacity:0;
    }

}

</style>

</head>

<body>

<div class="hearts">

<span style="left:5%; animation-delay:0s;">♡</span>
<span style="left:15%; animation-delay:2s;">♡</span>
<span style="left:25%; animation-delay:4s;">♡</span>
<span style="left:35%; animation-delay:1s;">♡</span>
<span style="left:45%; animation-delay:3s;">♡</span>
<span style="left:55%; animation-delay:5s;">♡</span>
<span style="left:65%; animation-delay:2s;">♡</span>
<span style="left:75%; animation-delay:4s;">♡</span>
<span style="left:85%; animation-delay:1s;">♡</span>
<span style="left:95%; animation-delay:3s;">♡</span>

</div>

<h1>Jasuke Girls Memory ♡</h1>

<h2>
jay ♡ syifa <br>
sunghoon ♡ lia <br>
jake ♡ jeje
</h2>

<button class="music-btn" onclick="playMusic()">
♡ play music ♡
</button>

<audio id="music" loop>
    <source src="/static/enha.mp3" type="audio/mpeg">
</audio>

<script>

function playMusic(){

    var music = document.getElementById("music");

    music.volume = 0.3;

    music.play();

}

</script>

<div class="gallery">

<img src="/static/memory1.jpeg">
<img src="/static/memory2.jpeg">
<img src="/static/memory3.jpeg">
<img src="/static/memory4.jpeg">

</div>

<p>

thank u yaa guys udh mau jadi sahabat yang baik bahkan udah aku anggep keluarga buat aku ♡<br><br>

thank u udah selalu nerima aku baik buruknya dan selalu nasehatin aku kalau aku salah ♡<br><br>

buat cipa, aku mau bilang makasih juga karena kamu selalu sayang sama aku dan selalu kasih tau aku mana hal yang bener ataupun salah. makasih yaa udah mau bertahan temenan sama aku dari 2021 sampai sekarang meskipun kita jarang banget chat tapi tiap ketemu rasanya tetep nyambung ♡<br><br>

buat lia, aku juga mau makasih karena kamu udah mau temenan sama aku. awalnya ga expect kita bakal sedeket ini karena dulu cuma mention random aja, tapi ternyata malah jadi banyak hal yang bikin kita sefrekuensi ♡<br><br>

aku seneng banget punya sahabat kaya kalian, beneran aku percaya banget sama kalian sampai masuk ke third ig aku ♡<br><br>

rasanya waktu kemarin main bareng kalian aku bisa jadi diri sendiri tanpa harus canggung sama sekali ♡<br><br>

makasih yaa udah nyempetin waktu bahkan sampai ambil cuti demi bisa ketemu dan main sama aku ♡<br><br>

makasih juga buat bucketnya, serius aku seneng banget dan sekarang aku pajang di kamar ♡<br><br>

buat cipa aku doain semoga someday kamu bisa ketemu jay ♡<br><br>

buat lia aku juga doain semoga kamu bisa ketemu sunghoon lagi nanti ♡<br><br>

wishlist aku suatu hari nanti kalau ada rezeki lebih pengen banget bisa nonton enha bareng-bareng sama kalian satu section biar kita sama-sama happy ♡<br><br>

pokoknya i love you guys always ♡

</p>

</body>

</html>
"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)