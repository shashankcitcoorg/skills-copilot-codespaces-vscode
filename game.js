// Truth or Dare Game Logic

const truths = [
    "What is the most embarrassing thing you've ever done?",
    "What is your biggest fear?",
    "Have you ever lied to your best friend? About what?",
    "What is the worst gift you've ever received?",
    "What is your most unusual talent?",
    "Have you ever cheated on a test?",
    "What is the strangest dream you've ever had?",
    "What's the longest you've gone without showering?",
    "What's the most childish thing you still do?",
    "What's a secret you've never told anyone?",
    "Who was your first crush?",
    "What's the worst date you've ever been on?",
    "Have you ever talked behind someone's back?",
    "What's something you're glad your parents don't know about?",
    "What's the most trouble you've ever gotten into?",
    "What's your most embarrassing moment in school?",
    "Have you ever stolen anything?",
    "What's the weirdest thing you've searched online?",
    "What's your biggest insecurity?",
    "If you could change one thing about yourself, what would it be?"
];

const dares = [
    "Do 20 pushups right now!",
    "Sing a song chosen by the group.",
    "Dance with no music for 1 minute.",
    "Let someone tickle you for 30 seconds.",
    "Do your best impression of someone in the room.",
    "Speak in an accent for the next 3 rounds.",
    "Let the group go through your phone for 1 minute.",
    "Post an embarrassing photo on social media.",
    "Eat a spoonful of a condiment chosen by the group.",
    "Do 50 jumping jacks.",
    "Call a random contact and sing 'Happy Birthday' to them.",
    "Let someone draw on your face with a marker.",
    "Switch clothes with someone for the next round.",
    "Talk without closing your mouth.",
    "Do the worm dance move.",
    "Let someone give you a new hairstyle.",
    "Wear socks on your hands for the next 10 minutes.",
    "Pretend to be a monkey for 1 minute.",
    "Let someone write something on your forehead.",
    "Do your best celebrity impression until someone guesses who it is."
];

// Get DOM elements
const welcomeScreen = document.getElementById('welcome-screen');
const challengeScreen = document.getElementById('challenge-screen');
const truthBtn = document.getElementById('truth-btn');
const dareBtn = document.getElementById('dare-btn');
const nextBtn = document.getElementById('next-btn');
const challengeType = document.getElementById('challenge-type');
const challengeText = document.getElementById('challenge-text');
const challengeCard = document.getElementById('challenge-card');

// Event listeners
truthBtn.addEventListener('click', () => showChallenge('truth'));
dareBtn.addEventListener('click', () => showChallenge('dare'));
nextBtn.addEventListener('click', resetGame);

// Function to get random item from array
function getRandomItem(array) {
    const randomIndex = Math.floor(Math.random() * array.length);
    return array[randomIndex];
}

// Function to show challenge
function showChallenge(type) {
    welcomeScreen.classList.remove('active');
    challengeScreen.classList.add('active');
    
    if (type === 'truth') {
        challengeType.textContent = 'Truth';
        challengeText.textContent = getRandomItem(truths);
        challengeCard.classList.remove('dare');
        challengeCard.classList.add('truth');
    } else {
        challengeType.textContent = 'Dare';
        challengeText.textContent = getRandomItem(dares);
        challengeCard.classList.remove('truth');
        challengeCard.classList.add('dare');
    }
}

// Function to reset game
function resetGame() {
    challengeScreen.classList.remove('active');
    welcomeScreen.classList.add('active');
}
