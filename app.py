import gradio as gr
import time
from agents import Orchestrator

# Initialize the central Orchestrator
orchestrator = Orchestrator()

# Localized strings for Screen 1
LOCALIZED_STRINGS = {
    "English": {
        "welcome": "Welcome to TerraHeal AI",
        "tagline": "Heal the Earth ♻️ Heal the Future",
        "rewards_title": "Dynamic Eco-Rewards Dashboard 📊",
        "description": "Store waste for 30 days and unlock mega coupons! 🌍",
        "bronze_tier": "Bronze Tier (1-4 KG) 🥉",
        "silver_tier": "Silver Tier (5-14 KG) 🥈",
        "gold_tier": "Gold Tier (>=15 KG + 30 Days) 🥇",
        "bronze_desc": "5% - 10% coupons [Amazon.com/Walmart] or [Uber Eats/Starbucks]",
        "silver_desc": "15% - 20% coupons [Amazon.com/eBay] or [McDonald's/Subway]",
        "gold_desc": "30% Mega Coupon + $30 Amazon.com Gift Card or Uber Eats/Starbucks Voucher",
        "next_btn": "Next ➜"
    },
    "English-IN": {
        "welcome": "Welcome to TerraHeal AI India",
        "tagline": "Heal the Earth ♻️ Heal the Future",
        "rewards_title": "Dynamic Eco-Rewards Dashboard 📊",
        "description": "Store waste for 30 days and unlock mega coupons! 🌍",
        "bronze_tier": "Bronze Tier (1-4 KG) 🥉",
        "silver_tier": "Silver Tier (5-14 KG) 🥈",
        "gold_tier": "Gold Tier (>=15 KG + 30 Days) 🥇",
        "bronze_desc": "5% - 10% coupons [Amazon/Myntra] or [Swiggy/Zomato]",
        "silver_desc": "15% - 20% coupons [Flipkart/Amazon] or [Zomato/Swiggy]",
        "gold_desc": "30% Mega Coupon + ₹200 Amazon Gift Card or Swiggy/Zomato Voucher",
        "next_btn": "Next ➜"
    },
    "Telugu": {
        "welcome": "టెర్రాహీల్ AI కి సుస్వాగతం",
        "tagline": "భూమిని రక్షించండి ♻️ భవిష్యత్తును నిర్మించండి",
        "rewards_title": "డైనమిక్ ఎకో-రివార్డ్స్ డ్యాష్‌బోర్డ్ 📊",
        "description": "30 రోజుల పాటు వ్యర్థాలను నిల్వ చేయండి మరియు మెగా కూపన్‌లను పొందండి! 🌍",
        "bronze_tier": "బ్రాంజ్ పతకం (1-4 KG) 🥉",
        "silver_tier": "సిల్వర్ పతకం (5-14 KG) 🥈",
        "gold_tier": "గోల్డ్ పతకం (>=15 KG + 30 రోజులు) 🥇",
        "bronze_desc": "5% - 10% కూపన్లు [Amazon/Myntra] లేదా [Swiggy/Zomato]",
        "silver_desc": "15% - 20% కూపన్లు [Flipkart/Amazon] లేదా [Zomato/Swiggy]",
        "gold_desc": "30% మెగా కూపన్ + ₹200 Amazon గిఫ్ట్ కార్డ్ లేదా Swiggy/Zomato వోచర్",
        "next_btn": "తరువాత ➜"
    },
    "Hindi": {
        "welcome": "टेराहील AI में आपका स्वागत है",
        "tagline": "धरती को बचाएं ♻️ भविष्य संवारें",
        "rewards_title": "डायनेमिक इको-रिवॉर्ड्स डैशबोर्ड 📊",
        "description": "30 दिनों तक कचरा जमा करें और मेगा कूपन अनलॉक करें! 🌍",
        "bronze_tier": "कांस्य श्रेणी (1-4 KG) 🥉",
        "silver_tier": "रजत श्रेणी (5-14 KG) 🥈",
        "gold_tier": "स्वर्ण श्रेणी (>=15 KG + 30 दिन) 🥇",
        "bronze_desc": "5% - 10% कूपन [Amazon/Myntra] या [Swiggy/Zomato]",
        "silver_desc": "15% - 20% कूपन [Flipkart/Amazon] या [Zomato/Swiggy]",
        "gold_desc": "30% मेगा कूपन + ₹200 Amazon गिफ्ट कार्ड या Swiggy/Zomato वाउचर",
        "next_btn": "आगे बढ़ें ➜"
    },
    "Kannada": {
        "welcome": "ಟೆರ್ರಾಹೀಲ್ AI ಗೆ ಸುಸ್ವಾಗತ",
        "tagline": "ಭೂಮಿಯನ್ನು ಉಳಿಸಿ ♻️ ಭವಿಷ್ಯವನ್ನು ಬೆಳಗಿಸಿ",
        "rewards_title": "ಡೈನಾಮಿಕ್ ಎಕೋ-ರಿವಾರ್ಡ್ಸ್ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್ 📊",
        "description": "30 ದಿನಗಳ ಕಾಲ ಕಸ ಸಂಗ್ರಹಿಸಿ ಮತ್ತು ಮೆಗಾ ಕೂಪನ್ ಪಡೆಯಿರಿ! 🌍",
        "bronze_tier": "ಬ್ರಾಂಜ್ ಶ್ರೇಣಿ (1-4 KG) 🥉",
        "silver_tier": "ಸಿಲ್ವರ್ ಶ್ರೇಣಿ (5-14 KG) 🥈",
        "gold_tier": "ಗೋಲ್ಡ್ ಶ್ರೇಣಿ (>=15 KG + 30 ದಿನಗಳು) 🥇",
        "bronze_desc": "5% - 10% ಕೂಪನ್‌ಗಳು [Amazon/Myntra] ಅಥವಾ [Swiggy/Zomato]",
        "silver_desc": "15% - 20% ಕೂಪನ್‌ಗಳು [Flipkart/Amazon] ಅಥವಾ [Zomato/Swiggy]",
        "gold_desc": "30% ಮೆಗಾ ಕೂಪನ್ + ₹200 Amazon ಗಿಫ್ಟ್ ಕಾರ್ಡ್ ಅಥವಾ Swiggy/Zomato ವೋಚರ್",
        "next_btn": "ಮುಂದೆ ➜"
    },
    "Tamil": {
        "welcome": "டெர்ராஹீல் AI-க்கு உங்களை வரவேற்கிறோம்",
        "tagline": "பூமியை காப்போம் ♻️ எதிர்காலத்தை உருவாக்குவோம்",
        "rewards_title": "டைனமிக் சுற்றுச்சூழல் வெகுமதி டாஷ்போர்டு 📊",
        "description": "30 நாட்களுக்கு கழிவுகளை சேமித்து மெகா கூப்பன்களை திறக்கவும்! 🌍",
        "bronze_tier": "வெண்கல அடுக்கு (1-4 KG) 🥉",
        "silver_tier": "வெள்ளி அடுக்கு (5-14 KG) 🥈",
        "gold_tier": "தங்க அடுக்கு (>=15 KG + 30 நாட்கள்) 🥇",
        "bronze_desc": "5% - 10% கூப்பன்கள் [Amazon/Myntra] அல்லது [Swiggy/Zomato]",
        "silver_desc": "15% - 20% கூப்பன்கள் [Flipkart/Amazon] அல்லது [Zomato/Swiggy]",
        "gold_desc": "30% மெகா கூப்பன் + ₹200 Amazon பரிசு அட்டை அல்லது Swiggy/Zomato வவுச்சர்",
        "next_btn": "அடுத்து ➜"
    },
    "Spanish": {
        "welcome": "Bienvenido a TerraHeal AI",
        "tagline": "Sana la Tierra ♻️ Sana el Futuro",
        "rewards_title": "Panel de Eco-Recompensas Dinámico 📊",
        "description": "¡Guarda residuos durante 30 días y desbloquea mega cupones! 🌍",
        "bronze_tier": "Nivel Bronce (1-4 KG) 🥉",
        "silver_tier": "Nivel Plata (5-14 KG) 🥈",
        "gold_tier": "Nivel Oro (>=15 KG + 30 Días) 🥇",
        "bronze_desc": "Cupones del 5% al 10% [Amazon.com/Walmart] o [Uber Eats/Starbucks]",
        "silver_desc": "Cupones del 15% al 20% [Amazon.com/eBay] o [McDonald's/Subway]",
        "gold_desc": "Cupón Mega del 30% + Tarjeta de Regalo Amazon.com de $30 o vale para Uber Eats/Starbucks",
        "next_btn": "Siguiente ➜"
    },
    "German": {
        "welcome": "Willkommen bei TerraHeal AI",
        "tagline": "Heile die Erde ♻️ Heile die Zukunft",
        "rewards_title": "Dynamisches Eco-Belohnungs-Dashboard 📊",
        "description": "Sammle 30 Tage lang Müll und schalte Mega-Coupons frei! 🌍",
        "bronze_tier": "Bronze-Stufe (1-4 KG) 🥉",
        "silver_tier": "Silber-Stufe (5-14 KG) 🥈",
        "gold_tier": "Gold-Stufe (>=15 KG + 30 Tage) 🥇",
        "bronze_desc": "5% - 10% Coupons [Amazon.com/Walmart] oder [Uber Eats/Starbucks]",
        "silver_desc": "15% - 20% Coupons [Amazon.com/eBay] oder [McDonald's/Subway]",
        "gold_desc": "30% Mega-Coupon + $30 Amazon.com Gutschein oder Uber Eats/Starbucks Gutschein",
        "next_btn": "Weiter ➜"
    },
    "French": {
        "welcome": "Bienvenue sur TerraHeal AI",
        "tagline": "Guérir la Terre ♻️ Guérir l'Avenir",
        "rewards_title": "Tableau de Bord des Éco-Récompenses 📊",
        "description": "Stockez les déchets pendant 30 jours et débloquez des méga coupons ! 🌍",
        "bronze_tier": "Niveau Bronze (1-4 KG) 🥉",
        "silver_tier": "Niveau Argent (5-14 KG) 🥈",
        "gold_tier": "Niveau Or (>=15 KG + 30 Jours) 🥇",
        "bronze_desc": "Coupons de 5% à 10% [Amazon.com/Walmart] ou [Uber Eats/Starbucks]",
        "silver_desc": "Coupons de 15% à 20% [Amazon.com/eBay] ou [McDonald's/Subway]",
        "gold_desc": "Méga Coupon de 30% + Carte Cadeau Amazon.com de 30$ ou bon Uber Eats/Starbucks",
        "next_btn": "Suivant ➜"
    },
    "Mandarin": {
        "welcome": "欢迎使用 TerraHeal AI",
        "tagline": "治愈地球 ♻️ 治愈未来",
        "rewards_title": "动态环保奖励面板 📊",
        "description": "储存垃圾30天以解锁超级优惠券！ 🌍",
        "bronze_tier": "铜牌等级 (1-4 KG) 🥉",
        "silver_tier": "银牌等级 (5-14 KG) 🥈",
        "gold_tier": "金牌等级 (>=15 KG + 30 天) 🥇",
        "bronze_desc": "5% - 10% 优惠券 [Amazon.com/Walmart] 或 [Uber Eats/Starbucks]",
        "silver_desc": "15% - 20% 优惠券 [Amazon.com/eBay] 或 [McDonald's/Subway]",
        "gold_desc": "30% 超级优惠券 + $30 亚马逊礼品卡 或 Uber Eats/Starbucks 代金券",
        "next_btn": "下一步 ➜"
    },
    "Arabic": {
        "welcome": "مرحباً بكم في TerraHeal AI",
        "tagline": "داوِ الأرض ♻️ داوِ المستقبل",
        "rewards_title": "لوحة المكافآت البيئية التفاعلية 📊",
        "description": "قم بتخزين النفايات لمدة 30 يومًا لفتح كوبونات ضخمة! 🌍",
        "bronze_tier": "الفئة البرونزية (1-4 كجم) 🥉",
        "silver_tier": "الفئة الفضية (5-14 كجم) 🥈",
        "gold_tier": "الفئة الذهبية (>=15 كجم + 30 يومًا) 🥇",
        "bronze_desc": "كوبونات بقيمة 5% - 10% [Amazon.com/Walmart] أو [Uber Eats/Starbucks]",
        "silver_desc": "كوبونات بقيمة 15% - 20% [Amazon.com/eBay] أو [McDonald's/Subway]",
        "gold_desc": "كوبون ضخم بقيمة 30% + بطاقة هدايا بقيمة 30 دولاراً من Amazon.com أو قسيمة للشراء من Uber Eats/Starbucks",
        "next_btn": "التالي ➜"
    },
    "Portuguese": {
        "welcome": "Bem-vindo ao TerraHeal AI",
        "tagline": "Cure a Terra ♻️ Cure o Futuro",
        "rewards_title": "Painel Dinâmico de Eco-Recompensas 📊",
        "description": "Armazene resíduos por 30 dias e desbloqueie mega cupons! 🌍",
        "bronze_tier": "Nível Bronze (1-4 KG) 🥉",
        "silver_tier": "Nivel Prata (5-14 KG) 🥈",
        "gold_tier": "Nível Ouro (>=15 KG + 30 Dias) 🥇",
        "bronze_desc": "Cupons de 5% a 10% [Amazon.com/Walmart] ou [Uber Eats/Starbucks]",
        "silver_desc": "Cupons de 15% a 20% [Amazon.com/eBay] ou [McDonald's/Subway]",
        "gold_desc": "Mega Cupom de 30% + Cartão-Presente Amazon.com de $30 ou Voucher Uber Eats/Starbucks",
        "next_btn": "Próximo ➜"
    }
}

# Supported languages list
LANGUAGES = list(LOCALIZED_STRINGS.keys())

# Premium custom CSS styling
CSS_THEME = """
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap');

:root {
    --bg-dark: #0b0f19;
    --bg-card: rgba(255, 255, 255, 0.03);
    --border-color: rgba(255, 255, 255, 0.06);
    --primary-green: #2ecc71;
    --primary-green-glow: rgba(46, 204, 113, 0.3);
    --text-white: #f3f4f6;
    --text-gray: #9ca3af;
    --soil-brown: #5d4037;
}

body, .gradio-container {
    background-color: var(--bg-dark) !important;
    font-family: 'Outfit', sans-serif !important;
    color: var(--text-white) !important;
}

/* Splash Screen Overlay */
.splash-container {
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    background: #ffffff;
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 99999;
    transition: opacity 1s ease-out, visibility 1s ease-out;
}
.globe-circle {
    width: 320px;
    height: 320px;
    border-radius: 50%;
    background: #e2f9e9;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    box-shadow: 0 15px 35px rgba(46, 204, 113, 0.25);
    animation: floating-pulse 2.5s infinite ease-in-out;
}
.globe-circle h1 {
    font-family: 'Outfit', sans-serif;
    color: var(--soil-brown);
    margin: 0;
    font-size: 2.5rem;
    font-weight: 800;
    letter-spacing: -0.5px;
}
.globe-circle p {
    font-family: 'Outfit', sans-serif;
    color: var(--soil-brown);
    margin: 12px 0 0 0;
    font-size: 1rem;
    font-weight: 600;
    text-align: center;
}
.globe-circle p span {
    font-size: 1.4rem;
}

@keyframes floating-pulse {
    0%, 100% { transform: translateY(0) scale(1); }
    50% { transform: translateY(-10px) scale(1.03); }
}

/* Glassmorphism Cards */
.glass-card {
    background: var(--bg-card) !important;
    border: 1px solid var(--border-color) !important;
    backdrop-filter: blur(12px) !important;
    border-radius: 18px !important;
    padding: 24px !important;
    box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3) !important;
    transition: all 0.3s ease !important;
}
.glass-card:hover {
    border-color: rgba(46, 204, 113, 0.25) !important;
    box-shadow: 0 12px 40px 0 rgba(46, 204, 113, 0.08) !important;
}

/* Top Navigation & Mic */
.header-bar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 16px 24px;
    border-bottom: 1px solid var(--border-color);
    margin-bottom: 24px;
}

.voice-section {
    display: flex;
    align-items: center;
    gap: 15px;
}

.mic-btn {
    background: linear-gradient(135deg, #27ae60, #2ecc71) !important;
    border: none !important;
    border-radius: 50% !important;
    width: 60px !important;
    height: 60px !important;
    font-size: 26px !important;
    cursor: pointer !important;
    box-shadow: 0 4px 15px var(--primary-green-glow) !important;
    transition: all 0.3s ease !important;
    display: flex !important;
    justify-content: center !important;
    align-items: center !important;
    color: white !important;
}
.mic-btn:hover {
    transform: scale(1.1) !important;
    box-shadow: 0 6px 20px rgba(46, 204, 113, 0.5) !important;
}
.mic-btn:active {
    transform: scale(0.95) !important;
}

.status-badge {
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid var(--border-color);
    padding: 6px 14px;
    border-radius: 30px;
    font-size: 0.9rem;
    font-weight: 500;
    color: var(--text-gray);
}

/* Floating leaf animation elements */
#leaf-container {
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    pointer-events: none;
    z-index: 999999;
}
.leaf {
    position: absolute;
    font-size: 28px;
    opacity: 0;
    transform: translate(-50%, -50%);
}
@keyframes leaf-burst-float {
    0% {
        transform: translate(-50%, -50%) scale(0.5);
        opacity: 0;
    }
    15% {
        opacity: 1;
    }
    50% {
        transform: translate(calc(-50% + var(--tx)), calc(-50% + var(--ty))) rotate(180deg);
        opacity: 0.9;
    }
    100% {
        transform: translate(calc(-50% + var(--tx) * 1.1), calc(-50% + var(--ty) - 30px)) rotate(360deg);
        opacity: 0.8;
    }
}
@keyframes leaf-fall {
    0% {
        opacity: 0.8;
    }
    100% {
        transform: translate(calc(-50% + var(--tx) * 1.1), 105vh) rotate(540deg);
        opacity: 0;
    }
}

/* Premium Tables */
.reward-table-card {
    border-radius: 12px;
    overflow: hidden;
    margin-top: 15px;
}
.reward-row {
    display: flex;
    justify-content: space-between;
    padding: 12px 18px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.03);
}
.reward-row.header {
    background: rgba(46, 204, 113, 0.1);
    font-weight: 700;
    border-bottom: 1px solid rgba(46, 204, 113, 0.2);
}
.reward-row:last-child {
    border-bottom: none;
}

/* Standard components overrides */
.btn-primary {
    background: linear-gradient(135deg, #27ae60, #2ecc71) !important;
    border: none !important;
    color: white !important;
    font-weight: 600 !important;
    border-radius: 8px !important;
    transition: all 0.3s ease !important;
}
.btn-primary:hover {
    box-shadow: 0 4px 15px var(--primary-green-glow) !important;
    transform: translateY(-1px) !important;
}

.language-btn {
    background: rgba(255, 255, 255, 0.03) !important;
    border: 1px solid var(--border-color) !important;
    color: var(--text-white) !important;
    border-radius: 12px !important;
    padding: 14px !important;
    font-weight: 500 !important;
    transition: all 0.3s ease !important;
}
.language-btn:hover {
    background: rgba(46, 204, 113, 0.1) !important;
    border-color: var(--primary-green) !important;
    transform: scale(1.03) !important;
}

/* Earth Animation Box styling */
.earth-animation-box {
    background: rgba(255, 255, 255, 0.02) !important;
    border: 1px dashed var(--border-color) !important;
    border-radius: 12px !important;
    padding: 20px !important;
    margin-top: 20px !important;
    text-align: center !important;
    position: relative !important;
    overflow: hidden !important;
    height: 180px !important;
}
.animation-track {
    position: relative !important;
    width: 100% !important;
    height: 100% !important;
    display: flex !important;
    justify-content: space-around !important;
    align-items: center !important;
}
.earth-sphere {
    font-size: 70px !important;
    filter: grayscale(85%) contrast(110%);
    transition: filter 2s ease-in-out, transform 1s ease-in-out !important;
    animation: floating-earth 3s infinite ease-in-out !important;
}
.earth-sphere.happy {
    filter: grayscale(0%) saturate(120%) !important;
    animation: happy-dance 1.5s infinite ease-in-out !important;
}
.courier-truck {
    position: absolute !important;
    font-size: 40px !important;
    left: -100px !important;
    top: 40% !important;
    transform: translateY(-50%) !important;
    transition: left 3.5s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
}
.courier-truck.drive {
    left: calc(100% + 100px) !important;
}
@keyframes floating-earth {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-8px); }
}
@keyframes happy-dance {
    0%, 100% { transform: scale(1) rotate(0deg); }
    25% { transform: scale(1.04) rotate(3deg); }
    75% { transform: scale(1.04) rotate(-3deg); }
}
.sparkle {
    position: absolute !important;
    font-size: 20px !important;
    pointer-events: none !important;
    opacity: 0 !important;
}
@keyframes sparkle-fade {
    0% { transform: scale(0.5) rotate(0deg); opacity: 0; }
    50% { opacity: 1; }
    100% { transform: scale(1.2) rotate(180deg); opacity: 0; }
}
"""

EXTRA_HTML = """
<div id="splash-overlay" class="splash-container">
    <div class="globe-circle">
        <h1>TerraHeal AI</h1>
        <p>Heal the Earth <span style="color:#2ecc71;">♻️</span> Heal the Future</p>
    </div>
</div>
<div id="leaf-container"></div>
"""

EARTH_ANIMATION_HTML = """
<div class="earth-animation-box">
    <div style="font-weight: 700; margin-bottom: 8px; color: #2ecc71; font-size: 0.95rem;">♻️ Interactive Impact Demonstration</div>
    <div class="animation-track">
        <div id="animated-earth" class="earth-sphere">🤢</div>
        <div id="courier-truck" class="courier-truck">🚚</div>
        <div id="sparkles-container" style="position: absolute; width: 100%; height: 100%; top: 0; left: 0; pointer-events: none;"></div>
    </div>
</div>
"""

EXTRA_JS = """
<script>
// Splash screen timer
setTimeout(() => {
    const splash = document.getElementById('splash-overlay');
    if (splash) {
        splash.style.opacity = '0';
        setTimeout(() => {
            splash.style.display = 'none';
        }, 1000);
    }
}, 3000); // 3 seconds splash

// Leaf animation triggers
window.triggerLeafAnimation = function() {
    const container = document.getElementById('leaf-container');
    if (!container) return;
    container.innerHTML = '';
    
    // Spawn 20 leaves bursting outward
    for (let i = 0; i < 20; i++) {
        const leaf = document.createElement('div');
        leaf.className = 'leaf';
        leaf.style.left = '50%';
        leaf.style.top = '10%'; // near mic icon area
        
        const angle = Math.random() * Math.PI * 2;
        const distance = 40 + Math.random() * 120;
        const tx = Math.cos(angle) * distance;
        const ty = Math.sin(angle) * distance + 50; // float down/out
        
        leaf.style.setProperty('--tx', tx + 'px');
        leaf.style.setProperty('--ty', ty + 'px');
        leaf.style.animation = 'leaf-burst-float 3s forwards ease-out';
        leaf.innerHTML = '🍃';
        container.appendChild(leaf);
    }
};

window.stopLeafAnimation = function() {
    const container = document.getElementById('leaf-container');
    if (!container) return;
    const leaves = container.getElementsByClassName('leaf');
    for (let leaf of leaves) {
        leaf.style.animation = 'leaf-fall 1.5s forwards ease-in';
    }
};

// Web Speech Recognition Integration
let recognition;
if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    recognition = new SpeechRecognition();
    recognition.continuous = false;
    recognition.interimResults = false;
    
    recognition.onstart = function() {
        window.triggerLeafAnimation();
        // Update the status badge in UI
        const statusBadge = document.querySelector('.status-badge');
        if (statusBadge) {
            statusBadge.innerText = 'EcoVoice Status: Listening...';
            statusBadge.style.color = '#2ecc71';
        }
    };
    
    recognition.onresult = function(event) {
        const resultText = event.results[0][0].transcript;
        console.log("Speech detected: " + resultText);
        
        // Find the hidden transcript input and enter text
        const textInputs = document.querySelectorAll('textarea');
        for (let input of textInputs) {
            if (input.placeholder && (input.placeholder.includes("EcoVoice Speech") || input.placeholder.includes("EcoVoice voice"))) {
                input.value = resultText;
                // Dispatch event so Gradio updates state
                input.dispatchEvent(new Event('input', { bubbles: true }));
                
                // Click the submit button automatically
                setTimeout(() => {
                    const submitBtns = document.querySelectorAll('button');
                    for (let btn of submitBtns) {
                        if (btn.innerText && btn.innerText.includes("Submit Voice")) {
                            btn.click();
                            break;
                        }
                    }
                }, 300);
                break;
            }
        }
    };
    
    recognition.onend = function() {
        window.stopLeafAnimation();
        const statusBadge = document.querySelector('.status-badge');
        if (statusBadge) {
            statusBadge.innerText = 'EcoVoice Status: Idle';
            statusBadge.style.color = '#9ca3af';
        }
    };
    
    recognition.onerror = function(event) {
        console.error("Speech Recognition Error: ", event.error);
        window.stopLeafAnimation();
        const statusBadge = document.querySelector('.status-badge');
        if (statusBadge) {
            statusBadge.innerText = 'EcoVoice Error: ' + event.error;
            statusBadge.style.color = '#e74c3c';
        }
    };
}

window.startEcoVoiceListening = function() {
    if (recognition) {
        try {
            recognition.start();
        } catch (e) {
            console.warn("Recognition already running: ", e);
        }
    } else {
        alert("Web Speech API is not supported in this browser. Please use the simulated text box below the mic.");
    }
};

// Earth Animation sequence
window.triggerEarthAnimation = function() {
    const earth = document.getElementById('animated-earth');
    const truck = document.getElementById('courier-truck');
    if (!earth || !truck) return;
    
    // Reset
    earth.classList.remove('happy');
    earth.innerText = '🤢';
    truck.classList.remove('drive');
    truck.style.left = '-100px';
    
    // Start drive & transform
    setTimeout(() => {
        truck.classList.add('drive');
        setTimeout(() => {
            earth.innerText = '🌍😊';
            earth.classList.add('happy');
            triggerSparkles();
        }, 1800);
    }, 300);
};

function triggerSparkles() {
    const container = document.getElementById('sparkles-container');
    if (!container) return;
    container.innerHTML = '';
    for (let i = 0; i < 15; i++) {
        const sparkle = document.createElement('div');
        sparkle.className = 'sparkle';
        sparkle.style.left = Math.random() * 80 + 10 + '%';
        sparkle.style.top = Math.random() * 80 + 10 + '%';
        sparkle.style.animation = 'sparkle-fade 1.5s forwards ease-out';
        sparkle.style.animationDelay = (Math.random() * 0.4) + 's';
        sparkle.innerHTML = '✨';
        container.appendChild(sparkle);
    }
}
</script>
"""

# Gradio interface definition
with gr.Blocks(title="TerraHeal AI - Eco OS") as demo:
    # Embed the custom JavaScript/HTML
    gr.HTML(EXTRA_HTML)
    
    # State tracking component
    current_screen = gr.State(1)
    
    # Top Persistent Navigation Header
    with gr.Row(elem_classes="header-bar"):
        with gr.Column(scale=3):
            brand_header = gr.Markdown(
                "## ♻️ TerraHeal AI\n*Multi-Agent AI Recycling + Logistics + Reward Operating System*"
            )
        with gr.Column(scale=2, elem_classes="voice-section"):
            mic_btn = gr.Button("🎙️", elem_classes="mic-btn")
            status_badge = gr.Markdown("EcoVoice Status: Idle", elem_classes="status-badge")
            
            # Hook the mic button click to browser speech recognition
            # And also call leaf animation
            mic_btn.click(fn=None, js="window.startEcoVoiceListening")

    # Visible/Hidden components for EcoVoice Voice Assistant Text Fallback
    with gr.Accordion("EcoVoice Voice Assistant (Manual Text Input / STT Output)", open=False):
        voice_input = gr.Textbox(
            label="Speech Transcript Output / Type simulated voice query here",
            placeholder="EcoVoice Speech Input (e.g. 'I want to recycle plastic in Proddatur')",
            elem_id="voice-input"
        )
        submit_voice_btn = gr.Button("Submit Voice Command", variant="primary")
        voice_output_msg = gr.Markdown()
        
    # --- SCREEN 1: Global Language Selector & Dynamic Rewards Guide ---
    with gr.Column(visible=True) as screen_1_container:
        gr.Markdown("# 🌐 Select Your Language / మీ భాషను ఎంచుకోండి")
        
        # Grid of popular languages
        with gr.Row():
            lang_en = gr.Button("English (US/UK)", elem_classes="language-btn")
            lang_en_in = gr.Button("English-IN", elem_classes="language-btn")
            lang_te = gr.Button("Telugu (తెలుగు)", elem_classes="language-btn")
            lang_hi = gr.Button("Hindi (हिन्दी)", elem_classes="language-btn")
            
        with gr.Row():
            lang_ka = gr.Button("Kannada (ಕನ್ನಡ)", elem_classes="language-btn")
            lang_ta = gr.Button("Tamil (தமிழ்)", elem_classes="language-btn")
            lang_es = gr.Button("Spanish (Español)", elem_classes="language-btn")
            lang_de = gr.Button("German (Deutsch)", elem_classes="language-btn")
            
        with gr.Row():
            lang_fr = gr.Button("French (Français)", elem_classes="language-btn")
            lang_zh = gr.Button("Mandarin (中文)", elem_classes="language-btn")
            lang_ar = gr.Button("Arabic (العربية)", elem_classes="language-btn")
            lang_pt = gr.Button("Portuguese (Português)", elem_classes="language-btn")
            
        # Search Smart Fallback
        with gr.Row():
            lang_search = gr.Textbox(
                label="Search Your Language / More Languages +",
                placeholder="Type here (e.g. Italian, Japanese...)",
                scale=4
            )
            search_btn = gr.Button("Load Language", scale=1)

    # --- Screen 1 Dashboard (revealed after language selection) ---
    with gr.Column(visible=False, elem_classes="glass-card") as screen_1_dashboard:
        welcome_title = gr.Markdown("## Welcome to TerraHeal AI")
        tagline_subtitle = gr.Markdown("*Heal the Earth ♻️ Heal the Future*")
        
        gr.Markdown("### 🎁 Dynamic Eco-Rewards Matrix")
        
        # We display the coupon rewards guidelines dynamically using HTML
        rewards_table_html = gr.HTML()
        
        gr.Markdown("> [!TIP]\n> **Milestone Bonus:** Store 15 KG of waste for 30 days to receive flat Megacoupons and vouchers!")
        
        # Screen 1 Footer - Next Button to transition to Screen 2
        with gr.Row():
            next_btn_1 = gr.Button("Next ➜", variant="primary", elem_classes="btn-primary")

    # --- SCREEN 2: Smart Vision Scan & Global Policy ---
    with gr.Column(visible=False, elem_classes="glass-card") as screen_2_container:
        # User Retention Banner
        gr.Markdown(
            "## 📸 Smart Vision Scan\n"
            "> [!IMPORTANT]\n"
            "> **Store 15 KG waste for 30 days to win Flat Bonus!** 🏆"
        )
        
        with gr.Row():
            with gr.Column(scale=1):
                # Image Input supporting both webcam and upload
                waste_photo = gr.Image(
                    sources=["webcam", "upload"],
                    type="pil",
                    label="Upload Trash Photo (Webcam or File)"
                )
                
                # Results output panel
                waste_metrics = gr.HTML(
                    "<div style='border: 1px dashed var(--border-color); padding: 15px; border-radius: 8px; text-align: center; color: var(--text-gray);'>Results will appear here after upload...</div>"
                )
                upcycling_idea = gr.HTML("")
                
            with gr.Column(scale=1):
                # Right Side Live Policy Connect
                gr.Markdown(
                    "### 🌍 Global Environmental Compliance\n"
                    "TerraHeal AI aligns recycling activities with international governance guidelines:\n"
                    "- **UNCBD** (UN Convention on Biological Diversity)\n"
                    "- **UNFCCC** (UN Framework Convention on Climate Change)\n"
                    "- **UN SDGs** (Sustainable Development Goals: 11, 12, 13, 14, 15)\n"
                    "- **Paris Agreement & Basel/Rotterdam Conventions**"
                )
                
                # Clean Air Saved Meter
                gr.HTML(
                    '<div style="margin-top: 25px; background: rgba(255,255,255,0.02); border: 1px solid var(--border-color); border-radius: 12px; padding: 15px;">'
                    '<p style="margin: 0 0 8px 0; font-weight: 700; color: #2ecc71;">🍃 Active Compliance Tracker</p>'
                    '<p style="margin: 0 0 5px 0; font-size: 0.9rem; color: var(--text-gray);">Clean Air Saved Meter (Zero-Cost Static Simulation):</p>'
                    '<div style="background: rgba(255,255,255,0.05); border-radius: 10px; height: 22px; overflow: hidden; border: 1px solid rgba(255,255,255,0.1); position: relative;">'
                    '<div style="background: linear-gradient(90deg, #2ecc71, #27ae60); width: 95%; height: 100%; text-align: right; padding-right: 12px; color: white; font-size: 11px; line-height: 22px; font-weight: bold; position: absolute; left: 0; top: 0;">95%</div>'
                    '</div>'
                    '<p style="margin: 5px 0 0 0; font-size: 0.8rem; color: #2ecc71;">✓ UNCBD Article 10 Compliant | SDG 13 Target Reached</p>'
                    '</div>'
                )
        
        # Earth Animation Box
        gr.HTML(EARTH_ANIMATION_HTML)
        
        # Footer Navigation
        with gr.Row():
            start_process_btn = gr.Button("Start Process 🚀", variant="primary", elem_classes="btn-primary")
        
    # --- SCREEN 3: Dual-Location Setup & Gamified Interface ---
    with gr.Column(visible=False, elem_classes="glass-card") as screen_3_container:
        gr.Markdown(
            "## 📍 Location & Service Setup\n"
            "> [!TIP]\n"
            "> Use GPS for instant pincode detection, or type it manually."
        )

        with gr.Row():
            with gr.Column(scale=1):
                gr.Markdown("### 📡 Step 1: Choose Location Method")
                gps_btn   = gr.Button("📍 Use My Current Location (GPS)", variant="secondary")
                pincode_input = gr.Textbox(
                    label="Or Enter Pincode Manually",
                    placeholder="e.g. 516360",
                    max_lines=1
                )
                confirm_location_btn = gr.Button("Confirm Location ✅", variant="primary", elem_classes="btn-primary")
                location_status = gr.HTML("")

            with gr.Column(scale=1):
                gr.Markdown("### 🚛 Step 2: Choose Service")
                with gr.Row():
                    self_drop_btn = gr.Button("🏪 Self Drop", variant="secondary")
                    pickup_btn    = gr.Button("🚚 Doorstep Pickup", variant="secondary")

                service_info = gr.HTML(
                    "<div style='border:1px dashed var(--border-color); padding:14px; border-radius:8px; color:var(--text-gray); text-align:center;'>Select a service above...</div>"
                )

                # Eco Bag panel (shown after pickup selected)
                with gr.Column(visible=False) as eco_bag_panel:
                    gr.Markdown("#### 🛍️ Add to My Eco-Bag")
                    bag_weight_input = gr.Number(label="Waste Weight (KG)", value=1.0, minimum=0.1)
                    bag_days_input   = gr.Number(label="Days Stored So Far", value=1, minimum=1)
                    add_bag_btn      = gr.Button("Add to Eco-Bag 🛍️", variant="primary", elem_classes="btn-primary")
                    bag_status       = gr.HTML("")

        gr.Markdown("### 🌱 Green Game Zone – 30-Day Earth Transformation")
        day_slider = gr.Slider(minimum=1, maximum=30, value=1, step=1, label="Simulation Day")
        earth_game_display = gr.HTML(
            "<div style='text-align:center; font-size:80px; filter:grayscale(90%); transition: filter 1s;'>🌍</div>"
            "<p style='text-align:center; color:var(--text-gray); font-size:0.9rem;'>Day 1 — Polluted Earth. Keep recycling to heal it!</p>"
        )

        with gr.Row():
            next_btn_3 = gr.Button("Confirm & Route Waste ➜", variant="primary", elem_classes="btn-primary")

    # --- SCREEN 4: Smart Routing & Fallback Logic ---
    with gr.Column(visible=False, elem_classes="glass-card") as screen_4_container:
        gr.Markdown("## 🚀 Smart Routing & Fallback Logic")

        with gr.Row():
            with gr.Column(scale=1):
                gr.Markdown("### 📡 Courier Network Status (Live Ping)")
                courier_status_html = gr.HTML(
                    "<div style='color:var(--text-gray); padding:10px;'>Running ping test...</div>"
                )
                ping_btn = gr.Button("🔄 Refresh Ping", variant="secondary")

                gr.Markdown("### 📦 Route Decision")
                routing_result_html = gr.HTML("")

            with gr.Column(scale=1):
                gr.Markdown("### 📷 Bin QR Code Verification")
                gr.HTML(
                    '<div style="background:rgba(255,255,255,0.03); border:1px solid var(--border-color); '
                    'border-radius:12px; padding:20px; text-align:center;">'
                    '<div style="font-size:64px; margin-bottom:12px;">📷</div>'
                    '<p style="color:var(--text-gray); margin:0;">Scan the QR code on the bin to log your drop</p>'
                    '</div>'
                )
                scan_qr_btn = gr.Button("📷 Scan Bin QR Code", variant="secondary")
                qr_status   = gr.HTML("")

                gr.Markdown("#### ⚖️ Courier Weight Verification")
                courier_weight_input = gr.Number(label="Enter Verified Weight (KG)", value=2.0, minimum=0.1)
                verify_weight_btn    = gr.Button("✅ Verify Weight", variant="primary", elem_classes="btn-primary")
                weight_verify_status = gr.HTML("")

        with gr.Row():
            next_btn_4 = gr.Button("Weight Verified – Proceed to Rewards ➜", variant="primary", elem_classes="btn-primary")

    # --- SCREEN 5: Multi-Rewards & Coupon Release Blast ---
    with gr.Column(visible=False, elem_classes="glass-card") as screen_5_container:
        gr.Markdown("## 🎁 Rewards & Coupon Release")

        # Status tracker
        gr.HTML(
            '<div style="display:flex; justify-content:space-around; align-items:center; '
            'background:rgba(255,255,255,0.03); border:1px solid var(--border-color); '
            'border-radius:12px; padding:16px; margin-bottom:20px;">'
            '<div id="status-pickup" style="text-align:center;">'
            '  <div style="font-size:28px;">📦</div>'
            '  <div style="font-size:0.8rem; font-weight:700; color:#2ecc71;">Picked Up</div>'
            '</div>'
            '<div style="font-size:22px; color:var(--border-color);">──────</div>'
            '<div id="status-transit" style="text-align:center;">'
            '  <div style="font-size:28px;">🚚</div>'
            '  <div style="font-size:0.8rem; font-weight:700; color:var(--text-gray);">In Transit</div>'
            '</div>'
            '<div style="font-size:22px; color:var(--border-color);">──────</div>'
            '<div id="status-plant" style="text-align:center;">'
            '  <div style="font-size:28px;">🏭</div>'
            '  <div style="font-size:0.8rem; font-weight:700; color:var(--text-gray);">Reached Plant</div>'
            '</div>'
            '</div>'
        )

        # Notifications
        gr.HTML(
            '<div style="display:flex; gap:10px; flex-wrap:wrap; margin-bottom:18px;">'
            '<span style="background:rgba(46,204,113,0.1); border:1px solid #2ecc71; color:#2ecc71; '
            'padding:6px 14px; border-radius:20px; font-size:0.82rem; font-weight:600;">✅ Picked Up Alert</span>'
            '<span style="background:rgba(241,196,15,0.1); border:1px solid #f1c40f; color:#f1c40f; '
            'padding:6px 14px; border-radius:20px; font-size:0.82rem; font-weight:600;">⚖️ Weight Verified</span>'
            '<span style="background:rgba(231,76,60,0.1); border:1px solid #e74c3c; color:#e74c3c; '
            'padding:6px 14px; border-radius:20px; font-size:0.82rem; font-weight:600;">⏰ 7-Day Reminder Active</span>'
            '</div>'
        )

        tier_display = gr.HTML("")

        gr.Markdown("### 🎯 Choose Your Reward Category")
        with gr.Row():
            food_reward_btn     = gr.Button("🍔 Food Reward (Zomato / Swiggy / Uber Eats)",     variant="secondary")
            shopping_reward_btn = gr.Button("🛍️ Shopping Reward (Amazon / Flipkart / Walmart)", variant="secondary")

        coupon_display = gr.HTML("")
        restart_btn    = gr.Button("♻️ Start Over", variant="secondary")


    # --- BEHAVIOR & INTERACTION LOGIC ---
    
    # 1. Voice command submission logic
    def process_voice_command(text):
        if not text.strip():
            return "No voice input detected."
        
        # Safety Agent & Orchestrator Flow
        res = orchestrator.handle_voice_command(text)
        
        if res["status"] == "error":
            return f"❌ {res['message']}"
        
        # Return response in detected language
        return res["message"]

    submit_voice_btn.click(
        fn=process_voice_command,
        inputs=[voice_input],
        outputs=[voice_output_msg]
    )

    # 2. Language Selection triggers dashboard reveal and populates localized strings
    def load_localized_dashboard(lang_name):
        # Fallback to English if not supported
        if lang_name not in LOCALIZED_STRINGS:
            # Simple keyword search fallback
            found = False
            for supported_lang in LOCALIZED_STRINGS:
                if supported_lang.lower() in lang_name.lower():
                    lang_name = supported_lang
                    found = True
                    break
            if not found:
                lang_name = "English"

        # Update language in state
        orchestrator.state.user_language = lang_name
        
        strings = LOCALIZED_STRINGS[lang_name]
        
        # Determine region setup for coupons table
        is_india = lang_name in ["Telugu", "Hindi", "Kannada", "Tamil", "English-IN"]
        
        if is_india:
            table_content = f"""
            <div class="reward-table-card">
                <div class="reward-row header">
                    <div>Recycling Weight (Tier)</div>
                    <div>Coupons & Gift Vouchers</div>
                </div>
                <div class="reward-row">
                    <div><b>Bronze (1-4 KG)</b></div>
                    <div>5% - 10% coupons [Amazon/Myntra] or [Swiggy/Zomato]</div>
                </div>
                <div class="reward-row">
                    <div><b>Silver (5-14 KG)</b></div>
                    <div>15% - 20% coupons [Flipkart/Amazon] or [Zomato/Swiggy]</div>
                </div>
                <div class="reward-row">
                    <div><b>Gold (>=15 KG + 30 Days)</b></div>
                    <div>30% Mega Coupon + ₹200 Amazon Gift Card or Swiggy/Zomato Voucher</div>
                </div>
            </div>
            """
        else:
            table_content = f"""
            <div class="reward-table-card">
                <div class="reward-row header">
                    <div>Recycling Weight (Tier)</div>
                    <div>Coupons & Gift Vouchers</div>
                </div>
                <div class="reward-row">
                    <div><b>Bronze (1-4 KG)</b></div>
                    <div>5% - 10% coupons [Amazon.com/Walmart] or [Uber Eats/Starbucks]</div>
                </div>
                <div class="reward-row">
                    <div><b>Silver (5-14 KG)</b></div>
                    <div>15% - 20% coupons [Amazon.com/eBay] or [McDonald's/Subway]</div>
                </div>
                <div class="reward-row">
                    <div><b>Gold (>=15 KG + 30 Days)</b></div>
                    <div>30% Mega Coupon + $30 Amazon.com Gift Card or Uber Eats/Starbucks Voucher</div>
                </div>
            </div>
            """

        # Return updates
        return (
            gr.update(visible=False), # Hide selector
            gr.update(visible=True),  # Show dashboard
            f"# {strings['welcome']}",
            f"*{strings['tagline']}*",
            table_content,
            strings["next_btn"]
        )

    # Connect language buttons
    lang_en.click(fn=lambda: load_localized_dashboard("English"), outputs=[screen_1_container, screen_1_dashboard, welcome_title, tagline_subtitle, rewards_table_html, next_btn_1])
    lang_en_in.click(fn=lambda: load_localized_dashboard("English-IN"), outputs=[screen_1_container, screen_1_dashboard, welcome_title, tagline_subtitle, rewards_table_html, next_btn_1])
    lang_te.click(fn=lambda: load_localized_dashboard("Telugu"), outputs=[screen_1_container, screen_1_dashboard, welcome_title, tagline_subtitle, rewards_table_html, next_btn_1])
    lang_hi.click(fn=lambda: load_localized_dashboard("Hindi"), outputs=[screen_1_container, screen_1_dashboard, welcome_title, tagline_subtitle, rewards_table_html, next_btn_1])
    lang_ka.click(fn=lambda: load_localized_dashboard("Kannada"), outputs=[screen_1_container, screen_1_dashboard, welcome_title, tagline_subtitle, rewards_table_html, next_btn_1])
    lang_ta.click(fn=lambda: load_localized_dashboard("Tamil"), outputs=[screen_1_container, screen_1_dashboard, welcome_title, tagline_subtitle, rewards_table_html, next_btn_1])
    lang_es.click(fn=lambda: load_localized_dashboard("Spanish"), outputs=[screen_1_container, screen_1_dashboard, welcome_title, tagline_subtitle, rewards_table_html, next_btn_1])
    lang_de.click(fn=lambda: load_localized_dashboard("German"), outputs=[screen_1_container, screen_1_dashboard, welcome_title, tagline_subtitle, rewards_table_html, next_btn_1])
    lang_fr.click(fn=lambda: load_localized_dashboard("French"), outputs=[screen_1_container, screen_1_dashboard, welcome_title, tagline_subtitle, rewards_table_html, next_btn_1])
    lang_zh.click(fn=lambda: load_localized_dashboard("Mandarin"), outputs=[screen_1_container, screen_1_dashboard, welcome_title, tagline_subtitle, rewards_table_html, next_btn_1])
    lang_ar.click(fn=lambda: load_localized_dashboard("Arabic"), outputs=[screen_1_container, screen_1_dashboard, welcome_title, tagline_subtitle, rewards_table_html, next_btn_1])
    lang_pt.click(fn=lambda: load_localized_dashboard("Portuguese"), outputs=[screen_1_container, screen_1_dashboard, welcome_title, tagline_subtitle, rewards_table_html, next_btn_1])
    
    # Connect search button
    search_btn.click(
        fn=load_localized_dashboard,
        inputs=[lang_search],
        outputs=[screen_1_container, screen_1_dashboard, welcome_title, tagline_subtitle, rewards_table_html, next_btn_1]
    )

    # 3. Screen 2 Transitions & Processing
    def goto_screen_2():
        return (
            gr.update(visible=False), # Hide screen 1 dashboard
            gr.update(visible=True)   # Show screen 2 container
        )
        
    next_btn_1.click(
        fn=goto_screen_2,
        outputs=[screen_1_dashboard, screen_2_container]
    ).then(
        fn=None,
        js="window.triggerEarthAnimation"
    )

    def handle_image_upload(img):
        if img is None:
            return (
                "<div style='border: 1px dashed var(--border-color); padding: 15px; border-radius: 8px; text-align: center; color: var(--text-gray);'>Results will appear here after upload...</div>",
                ""
            )
        
        res = orchestrator.process_waste_photo(img)
        
        if not res["success"]:
            return (
                f"""
                <div style="border: 1px solid #e74c3c; background: rgba(231, 76, 60, 0.1); border-radius: 8px; padding: 15px; color: #e74c3c; font-weight: bold;">
                    ⚠️ Safety Filter: {res['error']}
                </div>
                """,
                ""
            )
            
        classification = res["classification"]
        scrap_value = res["scrap_value"]
        split = res["split"]
        upcycling = res["upcycling_suggestion"]
        
        split_items = [f"<b>{k.capitalize()}</b>: {v}%" for k, v in split.items()]
        split_str = " | ".join(split_items)
        
        metrics_html = f"""
        <div style="background: rgba(46, 204, 113, 0.05); border: 1px solid rgba(46, 204, 113, 0.2); border-radius: 12px; padding: 15px; margin-bottom: 12px;">
            <p style="margin: 0; color: #2ecc71; font-weight: 700; font-size: 1.15rem;">✓ Classification: {classification.capitalize()}</p>
            <p style="margin: 6px 0 0 0; color: var(--text-gray); font-size: 0.95rem;">{split_str}</p>
            <p style="margin: 8px 0 0 0; color: #f1c40f; font-size: 1.25rem; font-weight: 800;">Estimated Scrap Value: ₹{scrap_value}</p>
        </div>
        """
        
        upcycling_html = f"""
        <div style="background: rgba(155, 89, 182, 0.05); border: 1px solid rgba(155, 89, 182, 0.2); border-radius: 12px; padding: 15px;">
            <p style="margin: 0 0 6px 0; color: #9b59b6; font-weight: 700; font-size: 1rem;">💡 Upcycling Suggestion</p>
            <p style="margin: 0; color: var(--text-white); font-style: italic; font-size: 0.95rem;">"{upcycling}"</p>
        </div>
        """
        
        return metrics_html, upcycling_html
        
    waste_photo.change(
        fn=handle_image_upload,
        inputs=[waste_photo],
        outputs=[waste_metrics, upcycling_idea]
    ).then(
        fn=None,
        js="window.triggerEarthAnimation"
    )

    # --- Screen 3 Logic ---
    start_process_btn.click(
        fn=lambda: (gr.update(visible=False), gr.update(visible=True)),
        outputs=[screen_2_container, screen_3_container]
    )

    def use_gps_location():
        # Simulate GPS pincode detection
        import random
        mock_pincodes = ["500032", "516360", "600001", "110001", "400001"]
        pin = random.choice(mock_pincodes)
        orchestrator.state.pincode = pin
        orchestrator.state.location = f"GPS Location (Pincode: {pin})"
        return (
            pin,
            f'<div style="background:rgba(46,204,113,0.08); border:1px solid #2ecc71; border-radius:8px; padding:10px; color:#2ecc71; font-weight:600;">'
            f'📍 GPS Detected: {orchestrator.state.location}</div>'
        )

    gps_btn.click(
        fn=use_gps_location,
        outputs=[pincode_input, location_status]
    )

    def confirm_location_fn(pincode):
        if not pincode.strip():
            return '<div style="color:#e74c3c; padding:8px;">⚠️ Please enter or detect a pincode first.</div>'
        orchestrator.state.pincode = pincode.strip()
        return (
            f'<div style="background:rgba(46,204,113,0.08); border:1px solid #2ecc71; border-radius:8px; padding:10px; color:#2ecc71; font-weight:600;">'
            f'✅ Location confirmed: Pincode <b>{pincode.strip()}</b></div>'
        )

    confirm_location_btn.click(
        fn=confirm_location_fn,
        inputs=[pincode_input],
        outputs=[location_status]
    )

    def choose_self_drop():
        orchestrator.state.service_type = "self-drop"
        html = (
            '<div style="background:rgba(46,204,113,0.08); border:1px solid #2ecc71; border-radius:10px; padding:14px;">'
            '<p style="margin:0 0 8px 0; color:#2ecc71; font-weight:700;">🏪 Self Drop Selected — Instant Cash!</p>'
            '<p style="margin:0 0 8px 0; color:var(--text-gray);">Drop your waste at the nearest recycling shop and get paid on the spot.</p>'
            '<a href="https://www.google.com/maps/search/?api=1&query=recycling+center+near+me" target="_blank" '
            'style="background:linear-gradient(135deg,#27ae60,#2ecc71); color:white; padding:8px 18px; border-radius:6px; '
            'text-decoration:none; font-weight:600; display:inline-block;">📍 Open in Google Maps</a>'
            '</div>'
        )
        return html, gr.update(visible=False)

    def choose_pickup():
        orchestrator.state.service_type = "pickup"
        html = (
            '<div style="background:rgba(52,152,219,0.08); border:1px solid #3498db; border-radius:10px; padding:14px;">'
            '<p style="margin:0 0 6px 0; color:#3498db; font-weight:700;">🚚 Doorstep Pickup Selected</p>'
            '<p style="margin:0; color:var(--text-gray);">Add waste to your Eco-Bag and schedule a free doorstep pickup.</p>'
            '</div>'
        )
        return html, gr.update(visible=True)

    self_drop_btn.click(fn=choose_self_drop, outputs=[service_info, eco_bag_panel])
    pickup_btn.click(fn=choose_pickup,   outputs=[service_info, eco_bag_panel])

    def add_to_bag_fn(weight, days):
        result = orchestrator.add_to_eco_bag(float(weight), int(days))
        tier_color = {"Bronze": "#cd7f32", "Silver": "#aaa9ad", "Gold": "#ffd700"}[result["tier"]]
        html = (
            f'<div style="background:rgba(255,255,255,0.03); border:1px solid {tier_color}; border-radius:10px; padding:14px;">'
            f'<p style="margin:0 0 4px 0; color:{tier_color}; font-weight:800; font-size:1.1rem;">'
            f'{result["tier"]} Tier Unlocked 🏅</p>'
            f'<p style="margin:0; color:var(--text-gray); font-size:0.9rem;">Total: <b>{result["total_weight"]} KG</b> | '
            f'Days: <b>{result["total_days"]}</b> | '
            f'Progress: <b>{result["progress_percent"]}%</b></p>'
            f'<p style="margin:4px 0 0 0; color:var(--text-gray); font-size:0.85rem;">'
            f'Need {result["weight_remaining"]} KG more & {result["days_remaining"]} more days for Gold!</p>'
            '</div>'
        )
        return html

    add_bag_btn.click(fn=add_to_bag_fn, inputs=[bag_weight_input, bag_days_input], outputs=[bag_status])

    def update_earth_game(day):
        day = int(day)
        if day <= 10:
            emoji, caption, gray = "🌍", "Polluted Earth — Keep Recycling!", "grayscale(85%)"
        elif day <= 20:
            emoji, caption, gray = "🌿🌍", "Earth recovering — Semi-Green!", "grayscale(40%)"
        else:
            emoji, caption, gray = "🌳🌍✨", "Day 30 — FULL Green Transformation! 🍃🎉", "grayscale(0%) saturate(130%)"
        color = "#e74c3c" if day <= 10 else ("#f1c40f" if day <= 20 else "#2ecc71")
        return (
            f'<div style="text-align:center; font-size:80px; filter:{gray}; transition:filter 1s;">'
            f'{emoji}</div>'
            f'<p style="text-align:center; color:{color}; font-size:0.95rem; font-weight:600;">'
            f'Day {day} — {caption}</p>'
        )

    day_slider.change(fn=update_earth_game, inputs=[day_slider], outputs=[earth_game_display])

    def goto_screen_4():
        return gr.update(visible=False), gr.update(visible=True)

    next_btn_3.click(fn=goto_screen_4, outputs=[screen_3_container, screen_4_container])

    # --- Screen 4 Logic ---
    def run_courier_ping():
        status_map = orchestrator.routing_agent.get_logistics_status()
        rows = ""
        for courier, online in status_map.items():
            color  = "#2ecc71" if online else "#e74c3c"
            dot    = "🟢" if online else "🔴"
            label  = "Online" if online else "Offline"
            rows += (
                f'<div style="display:flex; justify-content:space-between; align-items:center; '
                f'padding:8px 12px; border-bottom:1px solid rgba(255,255,255,0.04);">'
                f'<span style="font-weight:600;">{dot} {courier}</span>'
                f'<span style="color:{color}; font-size:0.85rem; font-weight:700;">{label}</span>'
                f'</div>'
            )
        html = (
            '<div style="background:rgba(255,255,255,0.02); border:1px solid var(--border-color); border-radius:10px; overflow:hidden;">'
            + rows + '</div>'
        )
        return html

    def route_waste():
        pincode = orchestrator.state.pincode or "516360"
        res = orchestrator.request_routing(pincode)
        if res["service_type"] == "pickup":
            html = (
                f'<div style="background:rgba(46,204,113,0.08); border:1px solid #2ecc71; border-radius:10px; padding:14px;">'
                f'<p style="margin:0 0 6px 0; color:#2ecc71; font-weight:700;">✅ Direct Pickup Available</p>'
                f'<p style="margin:0 0 4px 0; color:var(--text-gray);">Partner: <b>{res.get("partner","DHL")}</b></p>'
                f'<p style="margin:0 0 4px 0; color:var(--text-gray);">Pickup: <b>{res.get("estimated_pickup_time","Tomorrow")}</b></p>'
                f'<p style="margin:0; color:var(--text-gray); font-size:0.85rem;">Tracking: {res.get("tracking_number","N/A")}</p>'
                '</div>'
            )
        elif res["service_type"] == "post_office_fallback":
            html = (
                '<div style="background:rgba(231,76,60,0.08); border:1px solid #e74c3c; border-radius:10px; padding:14px;">'
                '<p style="margin:0 0 6px 0; color:#e74c3c; font-weight:700;">⚠️ Remote Area — Post Office Fallback</p>'
                f'<p style="margin:0 0 4px 0; color:var(--text-gray);">{res.get("instruction","")}</p>'
                f'<p style="margin:0 0 4px 0; color:#f1c40f; font-weight:600;">📦 Shipping Label: {res.get("shipping_label","")}</p>'
                f'<p style="margin:0; color:var(--text-gray); font-size:0.85rem;">Nearest Hub: {res.get("hub_branch","")}</p>'
                '</div>'
            )
        else:
            html = (
                '<div style="background:rgba(52,152,219,0.08); border:1px solid #3498db; border-radius:10px; padding:14px;">'
                '<p style="margin:0 0 6px 0; color:#3498db; font-weight:700;">🏪 Self Drop Recommended</p>'
                f'<p style="margin:0; color:var(--text-gray);">{res.get("instruction","")}</p>'
                '</div>'
            )
        return html

    # Auto-run ping and routing when Screen 4 appears
    screen_4_container.elem_id = "screen-4"
    next_btn_3.click(
        fn=run_courier_ping,
        outputs=[courier_status_html]
    ).then(
        fn=route_waste,
        outputs=[routing_result_html]
    )

    ping_btn.click(fn=run_courier_ping, outputs=[courier_status_html])

    def scan_qr():
        return (
            '<div style="background:rgba(46,204,113,0.08); border:1px solid #2ecc71; '
            'border-radius:8px; padding:10px; color:#2ecc71; font-weight:700;">'
            '✅ QR Scan Successful — Bin ID: ECOB-2024-TH-001</div>'
        )

    scan_qr_btn.click(fn=scan_qr, outputs=[qr_status])

    def verify_weight_fn(weight):
        msg = orchestrator.confirm_courier_weight(float(weight))
        return (
            f'<div style="background:rgba(46,204,113,0.08); border:1px solid #2ecc71; '
            f'border-radius:8px; padding:10px; color:#2ecc71; font-weight:600;">✅ {msg}</div>'
        )

    verify_weight_btn.click(fn=verify_weight_fn, inputs=[courier_weight_input], outputs=[weight_verify_status])

    def goto_screen_5():
        tier = orchestrator.state.reward_status
        tier_color = {"Bronze": "#cd7f32", "Silver": "#aaa9ad", "Gold": "#ffd700"}.get(tier, "#2ecc71")
        tier_icon  = {"Bronze": "🥉", "Silver": "🥈", "Gold": "🥇"}.get(tier, "🏅")
        html = (
            f'<div style="text-align:center; background:rgba(255,255,255,0.03); border:1px solid {tier_color}; '
            f'border-radius:14px; padding:20px; margin-bottom:16px;">'
            f'<div style="font-size:60px;">{tier_icon}</div>'
            f'<p style="margin:8px 0 0 0; color:{tier_color}; font-size:1.4rem; font-weight:800;">{tier} Tier Achieved!</p>'
            f'<p style="margin:4px 0 0 0; color:var(--text-gray); font-size:0.9rem;">'
            f'Total Recycled: <b>{orchestrator.state.eco_bag_weight} KG</b> | '
            f'Days: <b>{orchestrator.state.recycling_days}</b></p>'
            '</div>'
        )
        return gr.update(visible=False), gr.update(visible=True), html

    next_btn_4.click(
        fn=goto_screen_5,
        outputs=[screen_4_container, screen_5_container, tier_display]
    )

    # --- Screen 5 Logic ---
    def claim_food_reward():
        coupon = orchestrator.claim_reward("food")
        return _coupon_blast_html(coupon, "🍔 Food")

    def claim_shopping_reward():
        coupon = orchestrator.claim_reward("shopping")
        return _coupon_blast_html(coupon, "🛍️ Shopping")

    def _coupon_blast_html(coupon, category):
        tier = orchestrator.state.reward_status
        tier_color = {"Bronze": "#cd7f32", "Silver": "#aaa9ad", "Gold": "#ffd700"}.get(tier, "#2ecc71")
        return (
            f'<div style="text-align:center; background:linear-gradient(135deg, rgba(255,255,255,0.03), rgba(46,204,113,0.06)); '
            f'border:2px solid {tier_color}; border-radius:16px; padding:28px;">'
            f'<div style="font-size:56px; animation:happy-dance 1s infinite;">🎉</div>'
            f'<p style="margin:10px 0 4px 0; color:{tier_color}; font-size:1.3rem; font-weight:800;">{category} Reward Unlocked!</p>'
            f'<div style="background:rgba(0,0,0,0.3); border:2px dashed {tier_color}; border-radius:10px; '
            f'padding:16px; margin:14px 0; display:inline-block; min-width:260px;">'
            f'<p style="margin:0; color:var(--text-gray); font-size:0.8rem; text-transform:uppercase; letter-spacing:2px;">Your Coupon Code</p>'
            f'<p style="margin:6px 0 0 0; color:#fff; font-size:1.6rem; font-weight:800; letter-spacing:3px;">{coupon}</p>'
            '</div>'
            f'<p style="margin:0; color:var(--text-gray); font-size:0.85rem;">🌍 Thank you for healing the Earth with TerraHeal AI!</p>'
            '</div>'
        )

    food_reward_btn.click(fn=claim_food_reward, outputs=[coupon_display]).then(
        fn=None, js="window.triggerEarthAnimation"
    )
    shopping_reward_btn.click(fn=claim_shopping_reward, outputs=[coupon_display]).then(
        fn=None, js="window.triggerEarthAnimation"
    )

    def restart_app():
        orchestrator.state.reset()
        return (
            gr.update(visible=True),   # screen_1_container
            gr.update(visible=False),  # screen_1_dashboard
            gr.update(visible=False),  # screen_2_container
            gr.update(visible=False),  # screen_3_container
            gr.update(visible=False),  # screen_4_container
            gr.update(visible=False),  # screen_5_container
        )

    restart_btn.click(
        fn=restart_app,
        outputs=[screen_1_container, screen_1_dashboard, screen_2_container,
                 screen_3_container, screen_4_container, screen_5_container]
    )


# Launch dev server on local port
if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7860, share=False, css=CSS_THEME, head=EXTRA_JS)
