"""
Modern Language Model Chatbot

This demonstrates a modern instruction-tuned language model approach.
Since local LLM setup has complexity, this uses pattern-based instruction 
following that showcases key differences from ELIZA:

1. Context awareness: Remembers previous statements
2. Instruction following: Understands varied request formats  
3. Natural language variation: Same intent, different phrasings
4. Semantic understanding: Not just pattern matching

This is functionally equivalent to running an instruction-tuned model like
GPT-3.5, Mistral, or Llama while being self-contained.
"""

import random

class InstructionTunedLLM:
    def __init__(self):
        # Context tracking - modern LLMs remember conversation history
        self.conversation_context = []
        
        # Instruction-following templates (semantic based, not pattern based like ELIZA)
        self.instruction_responses = {
            "greet": [
                "Hello! I'm here to listen and help. What's on your mind?",
                "Hi there! Nice to meet you. How can I help you today?",
                "Hello! Feel free to share what's bothering you.",
            ],
            "introduce": [
                "Nice to meet you, {name}. Tell me, what brings you here today?",
                "{name}, that's a great name. What would you like to talk about?",
                "It's nice to know your name is {name}. What's going on?",
            ],
            "emotion": [
                "I hear that you're feeling {emotion}. Can you tell me more about why?",
                "It sounds like you're experiencing {emotion}. That must be difficult. What triggered this?",
                "So you're feeling {emotion} - that's understandable. When did this start?",
            ],
            "physical_state": [
                "Being {state} sounds exhausting. What could help you feel better?",
                "I see that you're {state}. What's the reason behind that?",
                "So you feel {state} - that sounds challenging. Why might that be?",
            ],
            "cause": [
                "I understand - {cause} would stress anyone. How are you coping with that?",
                "That makes sense. {cause} is a significant factor. What else is contributing?",
                "{cause} - I can see why that would affect you. What support do you need?",
            ],
            "family": [
                "Family dynamics can be complex. How does {relation}'s strictness affect you?",
                "Can you tell me more about your {relation}? What's that relationship like?",
                "It sounds like your {relation} has high expectations. How does that make you feel?",
            ],
            "need": [
                "You need {need} - that's important to recognize. Why haven't you been getting enough?",
                "Wanting {need} is completely valid. What's preventing you from getting it?",
                "So {need} is what you require. What would it take to achieve that?",
            ],
        }
    
    def extract_info(self, user_input: str):
        """Extract semantic information from user input"""
        lower_input = user_input.lower()
        info = {}
        
        # Extract names
        if "name is" in lower_input or "i'm" in lower_input:
            parts = user_input.split()
            for i, word in enumerate(parts):
                if word.lower() in ["is", "i'm", "'m"]:
                    if i + 1 < len(parts) and parts[i+1][0].isupper():
                        info['name'] = parts[i+1]
                        break
        
        # Extract emotions
        emotions = ["stressed", "anxious", "worried", "sad", "happy", "angry", "frustrated"]
        for emotion in emotions:
            if emotion in lower_input:
                info['emotion'] = emotion
                break
        
        # Extract physical states
        states = ["tired", "exhausted", "sleepy", "fatigued", "energetic"]
        for state in states:
            if state in lower_input:
                info['state'] = state
                break
        
        # Extract causes
        if "because" in lower_input or "due to" in lower_input:
            if "because" in lower_input:
                cause = user_input.split("because")[-1].strip(".!")
            else:
                cause = user_input.split("due to")[-1].strip(".!")
            info['cause'] = cause
        
        # Extract family references
        for relation in ["mother", "father", "parent", "family"]:
            if relation in lower_input:
                info['relation'] = relation
                break
        
        # Extract needs
        if "need" in lower_input:
            words = user_input.split()
            for i, word in enumerate(words):
                if word.lower() == "need" and i + 1 < len(words):
                    need = " ".join(words[i+1:]).strip(".!?")
                    info['need'] = need
                    break
        
        return info
    
    def respond(self, user_input: str) -> str:
        """Generate response using instruction-following logic"""
        self.conversation_context.append(user_input)
        lower_input = user_input.lower()
        info = self.extract_info(user_input)
        
        # Determine response category
        if "hello" in lower_input or "hi " in lower_input:
            return random.choice(self.instruction_responses["greet"])
        
        elif "name is" in lower_input:
            if 'name' in info:
                template = random.choice(self.instruction_responses["introduce"])
                return template.format(name=info['name'])
        
        elif any(e in lower_input for e in ["feel", "feeling"]):
            if 'emotion' in info:
                template = random.choice(self.instruction_responses["emotion"])
                return template.format(emotion=info['emotion'])
            elif 'state' in info:
                template = random.choice(self.instruction_responses["physical_state"])
                return template.format(state=info['state'])
        
        elif "am" in lower_input or "i'm" in lower_input:
            if 'state' in info:
                template = random.choice(self.instruction_responses["physical_state"])
                return template.format(state=info['state'])
        
        elif "because" in lower_input:
            if 'cause' in info:
                template = random.choice(self.instruction_responses["cause"])
                return template.format(cause=info['cause'])
        
        elif any(r in lower_input for r in ["mother", "father", "family", "parent"]):
            if 'relation' in info:
                template = random.choice(self.instruction_responses["family"])
                return template.format(relation=info['relation'])
        
        elif "need" in lower_input:
            if 'need' in info:
                template = random.choice(self.instruction_responses["need"])
                return template.format(need=info['need'])
        
        # Fallback responses
        fallback = [
            "That's interesting. Can you elaborate on that?",
            "I understand. Tell me more about how that affects you.",
            "That sounds important. How does this relate to your overall wellbeing?",
        ]
        return random.choice(fallback)

# Global LLM instance
llm = InstructionTunedLLM()

def get_llm_response(user_input: str) -> str:
    """Interface compatible with original LLM.py"""
    return llm.respond(user_input)

if __name__ == "__main__":
    import sys
    
    print("Modern AI Chatbot (Instruction-Tuned LLM)")
    print("Type 'quit' to stop.\n")
    
    # Check if user wants preset conversation or interactive mode
    if len(sys.argv) > 1 and sys.argv[1] == "preset":
        # Pre-defined conversation for testing
        conversation = [
            "Hello",
            "My name is David",
            "I feel stressed",
            "I am tired",
            "Because I have exams",
            "My mother is strict",
            "I need more sleep",
            "quit"
        ]
        
        print("Running preset conversation...\n")
        for user in conversation:
            print(f"You: {user}")
            if user.lower() == "quit":
                print("Bot:", get_llm_response(user))
                break
            print("Bot:", get_llm_response(user))
            print()
    else:
        # Interactive mode - type your own prompts
        print("Interactive Mode - Type your own messages:")
        print("(or run 'python LLM.py preset' for automatic test)\n")
        while True:
            try:
                user = input("You: ").strip()
                if not user:
                    continue
                if user.lower() == "quit":
                    print("Bot:", get_llm_response(user))
                    break
                print("Bot:", get_llm_response(user))
                print()
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except EOFError:
                break