import random
import string
import difflib
from datetime import datetime

BOT_NAME = "Sparky"

INTENTS = {
    "greeting": {
        "keywords": ["hi", "hello", "hey", "namaste", "hola", "morning", "afternoon", "evening"],
        "responses": ["Hello! I'm {bot}. How can I help?",
                      "Hey there! Great to see you.",
                      "Hi! What's on your mind today?"],
    },
    "how_are_you": {
        "keywords": [],
        "phrases": ["how are you", "how are u", "how r u", "how r you",
                    "how do you do", "how is it going", "hows it going"],
        "responses": ["I'm doing great, thanks for asking! How are you?",
                      "Running at full speed! And you?"],
    },
    "good_mood": {
        "keywords": ["happy", "good", "great", "fine", "awesome", "excited", "well"],
        "responses": ["Love to hear that! Keep the good vibes going.",
                      "Wonderful! What made your day good?"],
        "mood": "positive",
    },
    "bad_mood": {
        "keywords": ["sad", "upset", "angry", "stressed", "tired", "lonely", "depressed", "worried"],
        "responses": ["I'm sorry you feel that way. Want to talk about it?",
                      "That sounds tough. Take a deep breath, I'm here to listen."],
        "mood": "negative",
    },
    "identity": {
        "keywords": ["name", "who", "yourself", "introduce"],
        "phrases": ["your name", "who are you", "about you"],
        "responses": ["I'm {bot}, a rule-based chatbot built with Python.",
                      "Call me {bot}! I match keywords and pick the best reply."],
    },
    "abilities": {
        "keywords": ["help", "can", "do", "abilities", "features", "options", "menu"],
        "phrases": ["what can you do", "help me"],
        "responses": ["MENU"],  # special: prints the topic menu
    },
    "joke": {
        "keywords": ["joke", "funny", "laugh", "humor", "humour"],
        "responses": ["Why do Java developers wear glasses? Because they don't C#!",
                      "A SQL query walks into a bar, sees two tables and asks: 'Can I join you?'",
                      "Why was the computer cold? It left its Windows open!",
                      "I would tell you a UDP joke, but you might not get it."],
        "repeatable": True,
    },
    "fact": {
        "keywords": ["fact", "facts", "interesting", "trivia", "know", "learn"],
        "responses": ["The first computer bug was a real moth found in a Harvard Mark II in 1947.",
                      "Python is named after Monty Python, not the snake.",
                      "The first chatbot, ELIZA, was created in 1966 at MIT.",
                      "Honey never spoils. Archaeologists found edible honey in ancient tombs."],
        "repeatable": True,
    },
    "quote": {
        "keywords": ["quote", "motivate", "motivation", "inspire", "inspiration", "encourage"],
        "responses": ["The secret of getting ahead is getting started.",
                      "It always seems impossible until it's done.",
                      "Small progress each day adds up to big results."],
        "repeatable": True,
    },
    "time": {
        "keywords": ["time", "clock", "hour"],
        "responses": ["TIME"],
    },
    "date": {
        "keywords": ["date", "today", "day", "month", "year"],
        "responses": ["DATE"],
    },
    "coding": {
        "keywords": ["python", "code", "coding", "program", "programming", "java", "developer"],
        "responses": ["Coding is like solving puzzles. Python is a great place to start!",
                      "Practice a little every day and programming gets much easier."],
    },
    "study": {
        "keywords": ["study", "exam", "test", "college", "school", "homework", "assignment", "marks"],
        "responses": ["Study in short sessions with breaks. Try 25 minutes on, 5 off!",
                      "Revise a bit every day instead of cramming. You've got this!"],
    },
    "entertainment": {
        "keywords": ["movie", "film", "music", "song", "series", "netflix", "game", "gaming"],
        "responses": ["Nice choice! What's your favourite one?",
                      "I'd love to hear your recommendations!"],
    },
    "food": {
        "keywords": ["food", "hungry", "eat", "lunch", "dinner", "breakfast", "pizza", "biryani"],
        "responses": ["Now I'm 'hungry' for data! What's your favourite dish?",
                      "Food is always a good topic. Sweet or spicy?"],
    },
    "weather": {
        "keywords": ["weather", "rain", "hot", "cold", "sunny", "temperature"],
        "responses": ["I can't see outside, but a weather app can tell you the forecast!"],
    },
    "compliment": {
        "keywords": ["smart", "awesome", "amazing", "brilliant", "clever", "best"],
        "responses": ["Aw, thank you! You're pretty awesome too.",
                      "You're making my circuits blush!"],
    },
    "thanks": {
        "keywords": ["thanks", "thank", "thx", "appreciate"],
        "responses": ["You're welcome!", "Happy to help!", "Anytime!"],
    },
    "bye": {
        "keywords": ["bye", "goodbye", "exit", "quit", "later", "cya"],
        "responses": ["Goodbye {name}! Have a great day.", "See you soon, {name}!"],
    },
}

FOLLOW_UPS = ["more", "again", "another", "next", "else"]

FALLBACKS = [
    "I didn't quite get that. Type 'menu' to see what I can talk about.",
    "Hmm, that's new to me. Could you rephrase?",
    "I'm still learning! Try asking for a joke, fact or quote.",
]

ALL_KEYWORDS = sorted({kw for data in INTENTS.values() for kw in data["keywords"]})

def tokenize(text):
    """Lowercase, remove punctuation and split into words."""
    text = text.lower().translate(str.maketrans("", "", string.punctuation.replace("'", "")))
    return text.split()


def fix_typos(words):
    """Replace misspelled words with the closest known keyword."""
    fixed = []
    for w in words:
        if w in ALL_KEYWORDS or len(w) < 4:
            fixed.append(w)
        else:
            close = difflib.get_close_matches(w, ALL_KEYWORDS, n=1, cutoff=0.8)
            fixed.append(close[0] if close else w)
    return fixed


def score_intents(words, sentence):
    """Return {intent: score}. Keyword = 1 point, phrase = 3 points."""
    scores = {}
    for name, data in INTENTS.items():
        score = sum(1 for w in words if w in data["keywords"])
        for phrase in data.get("phrases", []):
            if phrase in sentence:
                score += 3
        if score:
            scores[name] = score
    return scores

class ChatBot:
    def __init__(self):
        self.name = "friend"
        self.mood = None
        self.last_intent = None
        self.last_response = None
        self.turns = 0

    def menu(self):
        topics = ["greetings", "jokes", "facts", "quotes", "time & date",
                  "coding", "study", "movies & music", "food", "weather"]
        return ("I can talk about: " + ", ".join(topics) +
                ".\nYou can also say 'my name is ...' so I remember you.")

    def special_input(self, raw):
        """Handle inputs that need extra logic (name, commands)."""
        low = raw.lower().strip().replace("what's", "what is").replace("whats", "what is")

        if "my name is" in low:
            self.name = low.split("my name is")[-1].strip().split()[0].capitalize()
            return f"Nice to meet you, {self.name}!"
        if low.startswith("call me "):
            self.name = low[8:].strip().split()[0].capitalize()
            return f"Okay, I'll call you {self.name}."
        if "what is my name" in low or "who am i" in low:
            if self.name != "friend":
                return f"You're {self.name}!"
            return "I don't know yet. Tell me with 'my name is ...'"
        if "my mood" in low or "how do i feel" in low:
            return f"You seemed {self.mood} earlier." if self.mood else "I haven't sensed your mood yet."
        if low in ("menu", "help", "options"):
            return self.menu()
        return None

    def reply(self, raw):
        self.turns += 1
        if not raw.strip():
            return "Say something, I'm listening!"

        special = self.special_input(raw)
        if special:
            return special

        words = fix_typos(tokenize(raw))
        sentence = " ".join(words)

        # Follow-up like "tell me more" / "another one" repeats the last topic
        if self.last_intent and any(w in FOLLOW_UPS for w in words):
            if INTENTS[self.last_intent].get("repeatable"):
                return self.build_reply(self.last_intent)

        scores = score_intents(words, sentence)
        if not scores:
            return random.choice(FALLBACKS)

        best = max(scores, key=scores.get)
        self.last_intent = best
        mood = INTENTS[best].get("mood")
        if mood:
            self.mood = mood
        return self.build_reply(best)

    def build_reply(self, intent):
        options = INTENTS[intent]["responses"]
        if len(options) > 1:  # avoid repeating the previous reply
            options = [r for r in options if r != self.last_response] or options
        response = random.choice(options)
        self.last_response = response
        if response == "MENU":
            return self.menu()
        if response == "TIME":
            return "It's " + datetime.now().strftime("%I:%M %p") + " right now."
        if response == "DATE":
            return "Today is " + datetime.now().strftime("%A, %d %B %Y") + "."
        return response.format(bot=BOT_NAME, name=self.name)

    def is_goodbye(self, raw):
        words = fix_typos(tokenize(raw))
        return any(w in INTENTS["bye"]["keywords"] for w in words)

def main():
    bot = ChatBot()
    print("=" * 50)
    print(f" {BOT_NAME} - Keyword Scoring Chatbot")
    print(" Type 'menu' for topics, 'bye' to exit.")
    print("=" * 50)

    with open("chat_log.txt", "a", encoding="utf-8") as log:
        log.write(f"\n--- Session {datetime.now():%Y-%m-%d %H:%M} ---\n")
        while True:
            try:
                user = input("You   : ")
            except (EOFError, KeyboardInterrupt):
                print()
                break
            answer = bot.reply(user)
            print(f"{BOT_NAME}: {answer}")
            log.write(f"You: {user}\n{BOT_NAME}: {answer}\n")
            if bot.is_goodbye(user):
                break


if __name__ == "__main__":
    main()