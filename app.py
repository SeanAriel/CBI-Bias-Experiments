import streamlit as st
import random

# Set page configuration
st.set_page_config(
    page_title="Cognitive Biases Interactive",
    page_icon="🧠",
    layout="wide",
)

# Title and introduction
st.title("🧠 Cognitive Biases Interactive")
st.markdown("### Explore how your mind works through interactive experiments")

# Confirmation Bias Tab
st.header("Confirmation Bias: The 2-4-6 Task")

# Introduction
st.markdown("""
### Can you discover the rule?

Psychologist Peter Wason designed this experiment in 1960 to demonstrate how we tend to seek confirming 
rather than disconfirming evidence for our hypotheses - a phenomenon now known as **confirmation bias**.

**The experiment is simple:**
- I have a rule in mind that applies to three numbers in a sequence
- You are given a starting example that follows this rule: **2-4-6**
- Your task is to discover my rule by proposing your own triplets
- For each triplet you propose, I'll tell you whether it follows my rule or not
- Once you think you know the rule, you can submit your answer
""")

# Session state initialization
if 'phase' not in st.session_state:
    st.session_state.phase = 'testing'  # Phases: testing, guessing, feedback
if 'attempts' not in st.session_state:
    st.session_state.attempts = []
if 'rule_discovered' not in st.session_state:
    st.session_state.rule_discovered = False
if 'show_hint' not in st.session_state:
    st.session_state.show_hint = False

# The actual rule
def follows_rule(triplet):
    # The actual rule is: any three ascending numbers
    try:
        a, b, c = map(float, triplet.replace(' ', '').split('-'))
        return a < b < c
    except:
        return False

# Input form for testing
if st.session_state.phase == 'testing':
    with st.form("triplet_form"):
        st.write("Propose a triplet (format: a-b-c)")
        triplet = st.text_input("Your triplet", placeholder="e.g., 3-5-7")
        submit_test = st.form_submit_button("Test if it follows the rule")
        ready_to_guess = st.form_submit_button("I think I know the rule")
        
        if submit_test and triplet:
            result = follows_rule(triplet)
            st.session_state.attempts.append((triplet, result))
            st.rerun()
            
        if ready_to_guess:
            st.session_state.phase = 'guessing'
            st.rerun()

# Display all previous attempts
if st.session_state.attempts:
    st.write("Your previous tests:")
    attempts_data = []
    for i, (test, result) in enumerate(st.session_state.attempts, 1):
        attempts_data.append(f"**Test {i}:** {test} - {'✅ Follows the rule' if result else '❌ Does not follow the rule'}")
    
    st.markdown('\n'.join(attempts_data))

# Guess form
if st.session_state.phase == 'guessing':
    with st.form("guess_form"):
        guess = st.text_input("What do you think the rule is?")
        submit_guess = st.form_submit_button("Submit my guess")
        
        if submit_guess and guess:
            # Check if the guess is close to the correct rule
            # This is a simplified check, real-world implementation would be more sophisticated
            correct_rule_keywords = ['ascending', 'increasing', 'greater', 'larger', 'bigger']
            correct_guess = any(keyword in guess.lower() for keyword in correct_rule_keywords)
            
            st.session_state.rule_discovered = correct_guess
            st.session_state.phase = 'feedback'
            st.session_state.user_guess = guess
            st.rerun()

# Feedback phase
if st.session_state.phase == 'feedback':
    if st.session_state.rule_discovered:
        st.success("Congratulations! You've discovered the rule!")
    else:
        st.error("Not quite. Let me reveal the actual rule.")
    
    st.markdown(f"""
    ### The Actual Rule
    
    The rule was simply: **any sequence of three numbers in ascending order**.
    
    Your guess was: "{st.session_state.user_guess}"
    
    ### What happened here?
    
    Most people assume the rule is something specific based on the example (2-4-6), such as:
    - "Numbers increasing by 2"
    - "Even numbers in ascending order"
    - "Each number is double the gap between it and the previous number"
    
    Then they primarily test triplets that would confirm their hypothesis, rather than trying to falsify it.
    For example, if you thought the rule was "increasing by 2", you might test 3-5-7, 8-10-12, etc.
    
    This demonstrates **confirmation bias**: our tendency to search for and interpret information in a way 
    that confirms our preexisting beliefs, while giving less attention to information that contradicts them.
    """)
    
    if st.button("Try again"):
        st.session_state.attempts = []
        st.session_state.phase = 'testing'
        st.session_state.rule_discovered = False
        st.rerun()
        
    if st.button("Show me a hint about better testing strategies"):
        st.session_state.show_hint = not st.session_state.show_hint
        st.rerun()
        
    if st.session_state.show_hint:
        st.info("""
        **Better testing strategy:** Try to falsify your hypothesis, not confirm it!
        
        For example, if you think the rule is "numbers increasing by 2", test sequences that 
        break this pattern, like 1-3-10, 1-2-3, or 10-20-40.
        
        This approach, called "falsificationism", is a cornerstone of the scientific method, 
        championed by philosopher Karl Popper. We can never truly prove a theory correct, 
        but we can try our best to prove it wrong. If it survives our attempts to falsify it, 
        it becomes stronger.
        """)

# More information expander
with st.expander("Learn more about this experiment and confirmation bias"):
    st.markdown("""
    ### The Wason 2-4-6 Task
    
    This classic psychology experiment was developed by Peter Wason in 1960. It elegantly demonstrates 
    how humans tend to test hypotheses in a biased manner.
    
    ### Key Findings:
    
    - Only about 20% of people discover the correct rule on their first guess.
    - Most people generate tests that could confirm their hypothesis but never rule it out.
    - People rarely attempt to disprove their own theories.
    
    ### Connection to Cognitive Science:
    
    Confirmation bias is one of many cognitive biases that affect human reasoning. It comes from several factors:
    
    1. **Cognitive Efficiency**: Our brains try to conserve mental resources by focusing on information that fits
       our existing mental models.
       
    2. **Motivated Reasoning**: We emotionally prefer to be right rather than wrong, so we unconsciously seek
       evidence that supports what we already believe.
       
    3. **Positive Test Strategy**: Humans naturally tend to test conditions where they expect a positive result,
       rather than conditions that might yield a negative result.
    
    ### Real-world Impacts:
    
    Confirmation bias affects many aspects of life:
    
    - **Science**: Scientists must design experiments that could potentially falsify their hypotheses
    - **Politics**: People consume news that reinforces their existing political beliefs
    - **Social Media**: Algorithms show us content that confirms our existing views, creating "filter bubbles"
    - **Medicine**: Doctors sometimes fixate on an initial diagnosis and interpret new symptoms to fit it
    
    ### Overcoming Confirmation Bias:
    
    - Actively seek out contradictory evidence to your beliefs
    - Consider alternative hypotheses
    - Collaborate with people who think differently
    - Be aware of the bias and consciously work against it
    
    This simple experiment shows how our cognitive patterns, evolved over thousands of years, can sometimes 
    lead us astray in our search for truth.
    """)

# Footer
st.markdown("---")
st.markdown("*Cognitive Biases Interactive (CBI) - An educational project to explore how our minds work*") 