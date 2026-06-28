<template>
  <div class="home">
    <div class="hero">
      <div class="stars">✦ ✧ ✦ ✧ ✦</div>
      <h1 class="title">AI 塔罗占卜</h1>
      <p class="subtitle">通过塔罗牌进行自我探索和情绪反思</p>
      <router-link to="/reading" class="start-btn">
        开始占卜
      </router-link>
    </div>
    <div class="disclaimer">
      本产品内容仅用于娱乐和自我反思，不构成医疗、心理、法律、投资或其他专业建议。
    </div>
  </div>
</template>

<style scoped>
.home {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 20px;
}

.hero {
  text-align: center;
  animation: fadeIn 1s ease-in;
}

.stars {
  font-size: 24px;
  letter-spacing: 10px;
  margin-bottom: 30px;
  color: #ffd700;
}

.title {
  font-size: 48px;
  font-weight: bold;
  margin-bottom: 20px;
  background: linear-gradient(to right, #ffd700, #ff6b6b, #ffd700);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.subtitle {
  font-size: 18px;
  color: #b0b0d0;
  margin-bottom: 40px;
}

.start-btn {
  display: inline-block;
  padding: 16px 48px;
  font-size: 18px;
  font-weight: bold;
  color: #1a1a2e;
  background: linear-gradient(135deg, #ffd700, #ffaa00);
  border: none;
  border-radius: 50px;
  cursor: pointer;
  text-decoration: none;
  transition: transform 0.3s, box-shadow 0.3s;
  box-shadow: 0 4px 15px rgba(255, 215, 0, 0.3);
}

.start-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(255, 215, 0, 0.5);
}

.disclaimer {
  position: fixed;
  bottom: 20px;
  text-align: center;
  font-size: 12px;
  color: #808080;
  max-width: 80%;
  line-height: 1.5;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@media (max-width: 768px) {
  .title {
    font-size: 36px;
  }

  .subtitle {
    font-size: 16px;
  }

  .start-btn {
    padding: 14px 40px;
    font-size: 16px;
  }
}
</style>
