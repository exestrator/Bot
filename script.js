
const QUEST_TASKS = [
    "⚔️ Знайди стародавній меч у Забутому лісі.",
    "🐉 Переможи дракона, який охороняє скарб.",
    "💎 Знайди три магічні кристали.",
    "🏰 Досліди таємничий замок на вершині гори.",
    "🗝️ Відшукай золотий ключ від стародавньої скрині."
];

const INVENTORY_POOL = [
    "⚔️ Залізний меч",
    "🛡️ Захисний щит",
    "🧪 Чарівне зілля",
    "🗺️ Стара карта",
    "🔦 Смолоскип",
    "💎 Магічний кристал"
];

const MOOD_PHRASES = [
    "Сповнений енергії та готовий підкорювати гори! ⛰️",
    "Задумливо дивлюся на зоряне небо... ✨",
    "Трохи втомився біля багаття, але чекаю на похід 🔥",
    "Сьогодні чудовий день для нових пригод! 🌟",
    "Відчуваю, що попереду нас чекає щось неймовірне! 🧭"
];

const questText = document.getElementById("quest-text");
const questButton = document.getElementById("quest-button");
const questTimestamp = document.getElementById("quest-timestamp");

const inventoryList = document.getElementById("inventory-list");
const inventoryButton = document.getElementById("inventory-button");
const inventoryTimestamp = document.getElementById("inventory-timestamp");

const moodText = document.getElementById("mood-text");
const moodButton = document.getElementById("mood-button");
const moodTimestamp = document.getElementById("mood-timestamp");

const clickCountText = document.getElementById("click-count");

let clickCount = 0;

function updateActivity(timestamp) {
    timestamp.textContent = "Оновлено о " + new Date().toLocaleTimeString();

    clickCount++;
    clickCountText.textContent = "Виконано дій за сеанс: " + clickCount;
}

questButton.addEventListener("click", function () {
    const randomIndex = Math.floor(
        Math.random() * QUEST_TASKS.length
    );

    questText.textContent = QUEST_TASKS[randomIndex];

    updateActivity(questTimestamp);
});

inventoryButton.addEventListener("click", function () {
    const availableItems = [...INVENTORY_POOL];

    inventoryList.innerHTML = "";

    for (let i = 0; i < 3; i++) {
        const randomIndex = Math.floor(
            Math.random() * availableItems.length
        );

        const selectedItem = availableItems.splice(
            randomIndex, 1
        )[0];

        const listItem = document.createElement("li");

        listItem.textContent = selectedItem;

        inventoryList.appendChild(listItem);
    }

    updateActivity(inventoryTimestamp);
});

moodButton.addEventListener("click", function () {
    const randomIndex = Math.floor(
        Math.random() * MOOD_PHRASES.length
    );

    moodText.textContent = MOOD_PHRASES[randomIndex];

    updateActivity(moodTimestamp);
});

console.log("Провідник квесту успішно запущений!");
