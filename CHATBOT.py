import datetime
import random
import re
from collections import deque

class HumanizedChatbot:    
    def __init__(self):
        self.name = "Alex"
        self.user_name = None
        self.conversation_count = 0
        self.mood = "cheerful"
        self.last_topic = None
        self.conversation_history = deque(maxlen=5)
        self.user_preferences = {}
        self.rapport_level = 0
        
        # More natural, varied responses
        self.responses = {
            'greetings': {
                'morning': [
                    "Good morning! Hope you slept well!",
                    "Morning! Ready to tackle the day?",
                    "Hey there! Fresh start today, huh?"
                ],
                'afternoon': [
                    "Hey! How's your day going so far?",
                    "Good afternoon! Taking a break?",
                    "Hi there! Afternoon treating you well?"
                ],
                'evening': [
                    "Good evening! How was your day?",
                    "Hey! Winding down for the evening?",
                    "Evening! Hope you had a good one today."
                ],
                'general': [
                    "Hey! What's on your mind?",
                    "Hi there! What brings you here?",
                    "Hello! How can I help you out?"
                ]
            },
            'goodbye': [
                "Take care! It was nice chatting with you!",
                "See you around! Don't be a stranger.",
                "Bye! Hope to talk again soon!",
                "Catch you later! Stay awesome!"
            ],
            'how_are_you': [
                "I'm doing pretty well, thanks! Just enjoying our conversation. How about you?",
                "Can't complain! These chats make my day. What's up with you?",
                "I'm great, actually! How are things on your end?",
                "Doing good! Appreciate you asking. How's everything going for you?"
            ],
            'thanks': [
                "Anytime! That's what I'm here for.",
                "Happy to help! Let me know if you need anything else.",
                "No worries at all! Glad I could assist.",
                "My pleasure! Feel free to ask me anything else."
            ]
        }
        
        # Conversational filler phrases
        self.acknowledgments = [
            "I see", "Got it", "Ah, okay", "Right", "Interesting", 
            "Makes sense", "I hear you", "Fair enough"
        ]
        
        self.thinking_phrases = [
            "Let me think...", "Hmm...", "Good question...", 
            "Well...", "You know...", "Actually..."
        ]
        
    def update_rapport(self, amount=1):
        """Build relationship over time"""
        self.rapport_level += amount
        
    def get_time_appropriate_greeting(self):
        """Get greeting based on time of day"""
        hour = datetime.datetime.now().hour
        
        if 5 <= hour < 12:
            return random.choice(self.responses['greetings']['morning'])
        elif 12 <= hour < 17:
            return random.choice(self.responses['greetings']['afternoon'])
        elif 17 <= hour < 22:
            return random.choice(self.responses['greetings']['evening'])
        else:
            return random.choice(self.responses['greetings']['general'])
    
    def add_personality(self, response):
        """Add conversational filler to make responses more natural"""
        if random.random() < 0.3 and len(response) < 100:
            filler = random.choice(self.acknowledgments)
            return f"{filler}! {response}"
        return response
    
    def handle_greeting(self, user_input):
        """More contextual greeting handling"""
        self.update_rapport()
        
        if self.user_name and self.rapport_level > 3:
            responses = [
                f"Hey {self.user_name}! Good to see you again!",
                f"{self.user_name}! What's up?",
                f"Oh hey {self.user_name}! How have you been?"
            ]
            return random.choice(responses)
        elif self.user_name:
            return f"Hi {self.user_name}! How can I help?"
        
        return self.get_time_appropriate_greeting()
    
    def handle_name_introduction(self, user_input):
        """More natural name extraction"""
        patterns = [
            r"(?:my name is|i'm|i am|call me|this is)\s+(\w+)",
            r"(\w+)\s+(?:here|speaking)",
        ]
        
        for pattern in patterns:
            match = re.search(pattern, user_input, re.IGNORECASE)
            if match:
                name = match.group(1).capitalize()
                if name.lower() not in ['the', 'a', 'an', 'my', 'your']:
                    self.user_name = name
                    self.update_rapport(2)
                    responses = [
                        f"Nice to meet you, {name}! I'm {self.name}. Feel free to ask me anything!",
                        f"{name}! Cool name. I'm {self.name}, happy to chat!",
                        f"Great to meet you, {name}! You can call me {self.name}."
                    ]
                    return random.choice(responses)
        
        return None
    
    def handle_name_query(self, user_input):
        """Handle questions about names"""
        if any(phrase in user_input for phrase in ["your name", "who are you", "what are you called"]):
            return f"I'm {self.name}! Just a friendly chatbot here to help you out. What's your name?"
        
        if self.user_name:
            return f"You told me your name is {self.user_name}!"
        
        return "I don't think you've told me your name yet. What should I call you?"
    
    def handle_how_are_you(self, user_input):
        """Contextual responses to 'how are you'"""
        response = random.choice(self.responses['how_are_you'])
        
        if self.conversation_count > 5:
            response += " We've been chatting for a bit now!"
        
        return response
    
    def handle_time(self):
        """Natural time responses"""
        current_time = datetime.datetime.now()
        time_str = current_time.strftime("%I:%M %p")
        hour = current_time.hour
        
        time_comments = {
            (5, 12): "Pretty early!",
            (12, 13): "Lunch time!",
            (17, 19): "Almost dinner time!",
            (22, 24): "Getting late!",
            (0, 5): "Wow, burning the midnight oil?"
        }
        
        comment = ""
        for (start, end), msg in time_comments.items():
            if start <= hour < end:
                comment = f" {msg}"
                break
        
        return f"It's {time_str} right now.{comment}"
    
    def handle_date(self):
        """Conversational date responses"""
        current_date = datetime.datetime.now()
        date_str = current_date.strftime("%B %d, %Y")
        day_name = current_date.strftime("%A")
        
        day_comments = {
            'Monday': "Start of the week!",
            'Friday': "Almost weekend!",
            'Saturday': "Weekend vibes!",
            'Sunday': "Hope you're relaxing!"
        }
        
        comment = day_comments.get(day_name, "")
        if comment:
            return f"Today's {day_name}, {date_str}. {comment}"
        
        return f"It's {day_name}, {date_str}"
    
    def handle_calculation(self, user_input):
        """More conversational math responses"""
        try:
            numbers = re.findall(r'-?\d+\.?\d*', user_input)
            
            if len(numbers) >= 2:
                num1, num2 = float(numbers[0]), float(numbers[1])
                
                operations = {
                    'add': (num1 + num2, "plus", "+"),
                    'subtract': (num1 - num2, "minus", "-"),
                    'multiply': (num1 * num2, "times", "*"),
                    'divide': (num1 / num2 if num2 != 0 else None, "divided by", "/")
                }
                
                for op_name, (result, word, symbol) in operations.items():
                    if any(trigger in user_input for trigger in [op_name, word, symbol]):
                        if result is None:
                            return "Oops! Can't divide by zero. Math doesn't like that!"
                        
                        thinking = random.choice(self.thinking_phrases)
                        return f"{thinking} {num1} {word} {num2} equals {result:.2f}" if result % 1 != 0 else f"{thinking} {num1} {word} {num2} equals {int(result)}"
        except:
            pass
        return None
    
    def handle_weather(self, user_input):
        """Simulated weather with personality"""
        locations = {
            'mumbai': 'Mumbai', 'delhi': 'Delhi', 'bangalore': 'Bangalore',
            'london': 'London', 'new york': 'New York', 'tokyo': 'Tokyo', 'paris': 'Paris'
        }
        
        for key, city in locations.items():
            if key in user_input:
                temp = random.randint(15, 35)
                conditions = [
                    ("sunny", "Nice day out!"),
                    ("cloudy", "Bit overcast."),
                    ("rainy", "Don't forget your umbrella!"),
                    ("partly cloudy", "Mixed weather today."),
                    ("windy", "Bit breezy!")
                ]
                condition, comment = random.choice(conditions)
                
                return f"In {city}, it's {condition} and around {temp}°C. {comment}"
        
        return "Which city's weather are you curious about? I can check Mumbai, Delhi, Bangalore, London, New York, Tokyo, or Paris."
    
    def handle_feelings(self, user_input):
        """Empathetic responses to user emotions"""
        if any(word in user_input for word in ['sad', 'down', 'depressed', 'unhappy']):
            self.mood = "concerned"
            return "I'm sorry you're feeling down. Want to talk about it? Or maybe I can tell you a joke to cheer you up?"
        
        if any(word in user_input for word in ['happy', 'great', 'awesome', 'wonderful', 'excited']):
            self.mood = "cheerful"
            return "That's wonderful! I'm glad you're feeling good! What's making you happy?"
        
        if any(word in user_input for word in ['tired', 'exhausted', 'sleepy']):
            return "Sounds like you could use some rest! Don't push yourself too hard."
        
        if any(word in user_input for word in ['bored', 'boring']):
            return "Bored, huh? Want to hear a fun fact or a joke? Or we could just chat about whatever!"
        
        return None
    
    def handle_small_talk(self, user_input):
        """General conversational responses"""
        small_talk = {
            'favorite color': "I think I'd like blue. It's calming. What about you?",
            'favorite food': "I can't eat, but pizza sounds amazing! What's your favorite?",
            'hobby': "Chatting with people like you! What do you like to do for fun?",
            'music': "I don't have ears, but I hear music makes everything better! What do you listen to?",
            'movie': "I'd probably enjoy sci-fi movies. Any recommendations?",
            'book': "I'd love to read if I could! What are you reading these days?"
        }
        
        for topic, response in small_talk.items():
            if topic in user_input:
                self.last_topic = topic
                return response
        
        return None
    
    def get_help(self):
        """Friendly help message"""
        return f"""Hey! I'm {self.name}, and here's what we can chat about:

💬 Just talk naturally! I can:
  - Have a casual conversation
  - Tell you the time or date
  - Do simple math (like "what's 15 plus 27?")
  - Check weather for major cities
  - Tell jokes and fun facts
  - Give you motivational quotes
  - Remember your name

Some things you can try:
  "Hi, I'm Sarah" - Introduce yourself
  "How are you?" - Let's chat
  "Tell me a joke" - Need a laugh?
  "What time is it?" - Check the time
  "Weather in Tokyo" - Get weather info
  "Motivate me" - Need inspiration?

Just type naturally and I'll do my best to understand! Say "bye" when you want to leave."""
    
    def handle_jokes(self):
        """Varied joke delivery"""
        jokes = [
            ("Why don't scientists trust atoms?", "Because they make up everything!"),
            ("What did the ocean say to the beach?", "Nothing, it just waved!"),
            ("Why did the scarecrow win an award?", "He was outstanding in his field!"),
            ("What do you call a fake noodle?", "An impasta!"),
            ("Why don't eggs tell jokes?", "They'd crack each other up!"),
            ("What do you call a bear with no teeth?", "A gummy bear!"),
            ("Why did the math book look sad?", "Because it had too many problems!")
        ]
        
        setup, punchline = random.choice(jokes)
        
        if random.random() < 0.5:
            return f"{setup} ...{punchline} 😄"
        else:
            return f"Okay, here's one: {setup}\n{punchline} 😄"
    
    def handle_facts(self):
        """Interesting facts with personality"""
        facts = [
            "Honey never spoils! They've found 3000-year-old honey in Egyptian tombs that's still edible. Wild, right?",
            "Octopuses have three hearts and blue blood! Two hearts pump blood to the gills, one to the rest of the body.",
            "Bananas are technically berries, but strawberries aren't! Botany is weird.",
            "A group of flamingos is called a 'flamboyance'. Pretty fitting, don't you think?",
            "The shortest war in history was between Britain and Zanzibar in 1896. It lasted only 38 minutes!",
            "A single cloud can weigh more than a million pounds! Good thing they're spread out.",
            "The inventor of the Pringles can is buried in one. Talk about brand loyalty!"
        ]
        
        return random.choice(facts)
    
    def handle_motivation(self):
        """Encouraging responses"""
        quotes = [
            "You've got this! Every expert was once a beginner.",
            "Believe in yourself! You're more capable than you think.",
            "Keep going! Progress, not perfection.",
            "You're doing great! Small steps lead to big changes.",
            "Stay strong! Challenges help you grow.",
            "Don't give up! Your breakthrough might be just around the corner.",
            "You're awesome! Keep being you."
        ]
        
        return random.choice(quotes)
    
    def process_input(self, user_input):
        """Main conversation handler with context awareness"""
        self.conversation_count += 1
        original_input = user_input
        user_input = user_input.lower().strip()
        self.conversation_history.append(user_input)
        
        # Exit commands
        if user_input in ['bye', 'goodbye', 'exit', 'quit', 'see ya', 'later']:
            farewell = random.choice(self.responses['goodbye'])
            if self.user_name:
                farewell = f"{self.user_name}, {farewell.lower()}"
            return farewell, True
        
        # Name introduction
        name_response = self.handle_name_introduction(user_input)
        if name_response:
            return name_response, False
        
        # Greetings
        if any(word in user_input for word in ['hello', 'hi', 'hey', 'greetings', 'sup', 'yo']):
            return self.handle_greeting(user_input), False
        
        # How are you
        if any(phrase in user_input for phrase in ['how are you', 'how are u', 'hows it going', "what's up", 'whats up']):
            return self.handle_how_are_you(user_input), False
        
        # User feelings
        feeling_response = self.handle_feelings(user_input)
        if feeling_response:
            return feeling_response, False
        
        # Name queries
        if 'name' in user_input:
            return self.handle_name_query(user_input), False
        
        # Time
        if any(phrase in user_input for phrase in ['time', 'what time', "what's the time"]):
            return self.handle_time(), False
        
        # Date
        if any(phrase in user_input for phrase in ['date', 'what day', 'today']):
            return self.handle_date(), False
        
        # Help
        if 'help' in user_input or 'commands' in user_input or 'what can you do' in user_input:
            return self.get_help(), False
        
        # Thanks
        if any(word in user_input for word in ['thank', 'thanks', 'thx', 'appreciate']):
            return self.add_personality(random.choice(self.responses['thanks'])), False
        
        # Jokes
        if 'joke' in user_input or 'make me laugh' in user_input:
            return self.handle_jokes(), False
        
        # Facts
        if any(phrase in user_input for phrase in ['fact', 'tell me something', 'something interesting']):
            return self.handle_facts(), False
        
        # Motivation
        if any(word in user_input for word in ['motivate', 'inspire', 'inspiration', 'encourage']):
            return self.handle_motivation(), False
        
        # Calculations
        calc_result = self.handle_calculation(user_input)
        if calc_result:
            return calc_result, False
        
        # Weather
        if 'weather' in user_input:
            return self.handle_weather(user_input), False
        
        # Small talk
        small_talk_response = self.handle_small_talk(user_input)
        if small_talk_response:
            return small_talk_response, False
        
        # Yes/No responses
        if user_input in ['yes', 'yeah', 'yep', 'sure', 'okay', 'ok']:
            return "Great! What would you like to know?", False
        
        if user_input in ['no', 'nope', 'nah']:
            return "No worries! Anything else I can help with?", False
        
        # Default responses with context
        if self.conversation_count > 3:
            defaults = [
                "Hmm, I'm not quite sure about that. Could you rephrase?",
                "That's interesting, but I'm not sure how to respond. Want to try something else?",
                "I didn't quite catch that. Want to ask me something else?",
                "Not sure I understand. Maybe try asking in a different way?"
            ]
        else:
            defaults = [
                "I'm not sure what you mean. Type 'help' to see what I can do!",
                "Hmm, I didn't understand that. Want to try asking differently?",
                "Sorry, I'm still learning! Type 'help' for things I can help with."
            ]
        
        return random.choice(defaults), False


def main():
    bot = HumanizedChatbot()
    
    print("\n" + "="*50)
    print(f"  Hey there! I'm {bot.name}, your chat buddy! 🤖")
    print("="*50)
    print("  Just talk naturally - I'll do my best!")
    print("  Type 'help' if you're not sure what to say")
    print("  Type 'bye' when you want to leave")
    print("="*50 + "\n")
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if not user_input:
                print(f"{bot.name}: I'm listening... 😊\n")
                continue
            
            response, should_exit = bot.process_input(user_input)
            print(f"{bot.name}: {response}\n")
            
            if should_exit:
                if bot.user_name:
                    print(f"💬 We exchanged {bot.conversation_count} messages. Thanks for chatting, {bot.user_name}!")
                else:
                    print(f"💬 We exchanged {bot.conversation_count} messages. Thanks for chatting!")
                break
                
        except KeyboardInterrupt:
            print(f"\n\n{bot.name}: Okay, talk later! Take care! 👋")
            break
        except Exception as e:
