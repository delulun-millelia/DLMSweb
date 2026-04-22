// 投稿フォームの文字数カウント
const contentArea = document.getElementById("content");
if (contentArea) {
  const maxLen = 500;

  const counter = document.createElement("p");
  counter.style.cssText = "font-size:0.8rem; color:#aaa; text-align:right; margin-top:4px;";
  counter.textContent = `0 / ${maxLen}`;
  contentArea.parentNode.appendChild(counter);

  contentArea.addEventListener("input", () => {
    const len = contentArea.value.length;
    counter.textContent = `${len} / ${maxLen}`;
    counter.style.color = len >= maxLen * 0.9 ? "#e74c3c" : "#aaa";
  });
}
