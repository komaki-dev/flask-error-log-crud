window.addEventListener("DOMContentLoaded", () => {
    const icon = document.getElementById("baby-icon");
    const bubble = document.getElementById("speech-bubble");




        const phrases = [
    "今日も元気に生まれました！🐣",
    "またまた生まれましたね笑",
    "おめでとうございます！とっても元気なバグちゃんです！",
    "育ててくれてありがとう🐥",
    "やらかしは成長の証！🐣",
    "今日もバグちゃんが元気だね！",
    "また生まれたの？笑",
    "ログが増えてきて嬉しいな！",
    ];

    

     function speakRandom() {
    const message = phrases[Math.floor(Math.random() * phrases.length)];
    bubble.innerText = message;

    // 吹き出しを🐣の左下に配置（さっきのコード再利用）
    const rect = icon.getBoundingClientRect();
    bubble.style.position = "absolute";
    bubble.style.left = `${rect.left - 200}px`;
    bubble.style.top = `${rect.bottom + 10}px`;

    bubble.style.display = "block";

    setTimeout(() => {
      bubble.style.display = "none";
    }, 3000);
  }

  if (icon && bubble) {
    // 🐣クリック時にも喋る
    icon.addEventListener("click", speakRandom);

    // ✅ ページ読み込み時にも1回喋る
    speakRandom();
  }
});





