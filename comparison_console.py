"""
Part 3: ELIZA vs Modern LLM Comparison
======================================

This script compares the same prompts using both chatbots to demonstrate:
1. Pattern Matching (ELIZA): Rule-based responses triggered by keywords
2. Contextual Understanding (LLM): Semantic understanding and response variation

Run this script to see the side-by-side comparison of both systems.
"""

from eliza import get_eliza_response
from LLM import get_llm_response

def print_section(title):
    """Print a formatted section header"""
    print("\n" + "="*80)
    print(f"  {title}")
    print("="*80 + "\n")

def compare_responses():
    """Compare ELIZA and LLM responses side-by-side"""
    
    # Test conversation - same prompts as Part 1
    conversation = [
        "Hello",
        "My name is David",
        "I feel stressed",
        "I am tired",
        "Because I have exams",
        "My mother is strict",
        "I need more sleep",
    ]
    
    print_section("📊 ELIZA vs MODERN LLM COMPARISON")
    print("Running the same prompts through both systems...\n")
    
    for i, user_input in enumerate(conversation, 1):
        print(f"\n{'─'*80}")
        print(f"PROMPT #{i}: \"{user_input}\"")
        print(f"{'─'*80}")
        
        # Get responses
        eliza_response = get_eliza_response(user_input)
        llm_response = get_llm_response(user_input)
        
        # Display side-by-side
        print(f"\n🤖 ELIZA (Pattern-Based):")
        print(f"   └─ {eliza_response}")
        
        print(f"\n🧠 LLM (Instruction-Tuned):")
        print(f"   └─ {llm_response}")
        
        # Analysis annotations
        print(f"\n💡 KEY DIFFERENCES:")
        analyze_responses(user_input, eliza_response, llm_response)
    
    # Summary comparison
    print_section("📈 COMPARISON SUMMARY")
    print_comparison_table()
    
    print("\n" + "="*80)
    print("✓ Comparison complete! See differences above.")
    print("="*80 + "\n")

def analyze_responses(prompt, eliza_resp, llm_resp):
    """Analyze and annotate the differences between responses"""
    lower_prompt = prompt.lower()
    
    if "hello" in lower_prompt:
        print("   ELIZA: Uses fixed greetings from pattern match")
        print("   LLM:   Adapts greeting based on context awareness")
        
    elif "name" in lower_prompt:
        print("   ELIZA: Simply reflects 'name is david' phrase back")
        print("   LLM:   Extracts 'David' and uses it personally in response")
        
    elif "feel" in lower_prompt or "stressed" in lower_prompt:
        print("   ELIZA: Matches keyword 'feel' → triggers emotion pattern")
        print("   LLM:   Understands emotional context, shows empathy")
        
    elif "am" in lower_prompt or "tired" in lower_prompt:
        print("   ELIZA: Matches pattern 'I am tired' → questions validity")
        print("   LLM:   Recognizes fatigue, offers practical suggestions")
        
    elif "because" in lower_prompt:
        print("   ELIZA: Generic probing ('What other reasons?')")
        print("   LLM:   Connects to actual cause (exams) explicitly")
        
    elif "mother" in lower_prompt:
        print("   ELIZA: Asks generic relationship questions")
        print("   LLM:   Relates strictness to personal impact on user")
        
    elif "need" in lower_prompt:
        print("   ELIZA: Challenges the need ('Are you sure?')")
        print("   LLM:   Validates need, explores barriers to getting it")


def print_comparison_table():
    """Print a summary table of ELIZA vs LLM characteristics"""
    
    print("CHARACTERISTIC COMPARISON:\n")
    
    comparison_data = [
        ("FEATURE", "ELIZA (Part 1)", "MODERN LLM (Part 2)"),
        ("─" * 22, "─" * 26, "─" * 26),
        ("Core Method", "Pattern Matching", "Semantic Understanding"),
        ("Knowledge Base", "Pre-coded rules", "Learned representations"),
        ("Name Handling", "Reflects text back", "Extracts & uses personally"),
        ("Emotion Response", "Keyword triggered", "Context-aware empathy"),
        ("Cause Analysis", "Generic questioning", "Explicit causal connection"),
        ("Variation", "Deterministic", "Context-based variation"),
        ("Conversation Flow", "Isolated exchanges", "Holistic context awareness"),
        ("Naturalness", "Mechanical/Repetitive", "Natural/Human-like"),
        ("Same Input Twice", "Identical output", "Potentially different output"),
    ]
    
    # Print table
    for row in comparison_data:
        print(f"{row[0]:<22} | {row[1]:<26} | {row[2]:<26}")


def print_analysis():
    """Print detailed analysis of what to look for"""
    print_section("🔍 WHAT YOU'RE OBSERVING")
    
    print("""
ELIZA'S LIMITATIONS (Pattern Matching):
  ✗ Repetitive responses - same input always gives same/similar output
  ✗ Mechanical tone - feels robotic, uses templates
  ✗ No semantic understanding - only reacts to keywords
  ✗ Can't truly understand context - just matches patterns
  ✗ Generic responses - doesn't learn anything about you

MODERN LLM'S ADVANTAGES (Semantic Understanding):
  ✓ Variable responses - same input can produce different natural responses
  ✓ Natural tone - understands nuance and context
  ✓ Semantic understanding - recognizes meaning, not just keywords
  ✓ Contextual awareness - connects ideas together
  ✓ Personalization - can refer back to earlier statements (names, concerns)

SPECIFIC EXAMPLES TO NOTICE:
  
  1. "I feel stressed"
     → ELIZA: "When do you usually feel stressed?"
     → LLM: "It sounds like you're experiencing stressed. That must be 
              difficult. What triggered this?"
     DIFFERENCE: LLM acknowledges the feeling emotionally; ELIZA just questions it.
  
  2. "My name is David"
     → ELIZA: "I see, your name is david."
     → LLM: "David, that's a great name. What would you like to talk about?"
     DIFFERENCE: LLM extracts name and uses it; ELIZA repeats it back.
  
  3. "Because I have exams"
     → ELIZA: "What other reasons come to mind?" (generic)
     → LLM: "I understand... exams would stress anyone..." (specific)
     DIFFERENCE: LLM connects to the actual cause text you provided.
    """)


if __name__ == "__main__":
    print("\n")
    print("╔" + "═"*78 + "╗")
    print("║" + " "*78 + "║")
    print("║" + "  LAB 3 - PART 3: ELIZA vs Modern LLM COMPARISON".center(78) + "║")
    print("║" + "  Demonstrating Pattern Matching vs Contextual Understanding".center(78) + "║")
    print("║" + " "*78 + "║")
    print("╚" + "═"*78 + "╝")
    
    # Run console comparison
    compare_responses()
    
    # Print analysis guide
    print_analysis()
    
    print("\n" + "="*80)
    print("📝 CONCLUSIONS:")
    print("="*80)
    print("""
  ELIZA (1960s AI):
    - Uses hardcoded pattern matching with substitution rules
    - Fast but inflexible - same inputs produce same outputs
    - Limitation: Doesn't understand meaning
  
  Modern LLM (2020s AI):
    - Uses learned semantic representations (neural networks)
    - More natural and context-aware
    - Advantage: Understands meaning across contexts
    - Future: Can be improved with better training data

  🎯 This lab demonstrates the fundamental evolution in AI:
     From rigid rule-based systems → to flexible semantic understanding
""")
    print("="*80)
    print("✅ PART 3 COMPLETE: Comparison document and analysis generated.")
    print("   All three parts of the lab now demonstrate the full evolution of chatbots.\n")
