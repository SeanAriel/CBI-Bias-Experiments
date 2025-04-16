import streamlit as st

# Set page configuration
st.set_page_config(
    page_title="Cognitive Biases Explorer",
    page_icon="🧠",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Custom CSS for a cleaner look
st.markdown("""
<style>
    .main {
        padding: 2rem 3rem;
        max-width: 800px;
        margin: 0 auto;
    }
    h1 {
        color: #1E3A8A;
        margin-bottom: 1.5rem;
    }
    h3 {
        margin-top: 1.5rem;
        margin-bottom: 1rem;
        color: #2563EB;
    }
    .stButton button {
        background-color: #2563EB;
        color: white;
        border-radius: 4px;
        padding: 0.5rem 1rem;
        border: none;
        font-weight: 500;
    }
    .stButton button:hover {
        background-color: #1E40AF;
    }
    .stExpander {
        border: 1px solid #E5E7EB;
        border-radius: 8px;
        margin-top: 2rem;
    }
    .stForm {
        background-color: #F3F4F6;
        padding: 1.5rem;
        border-radius: 8px;
        margin-bottom: 1.5rem;
    }
    .results-container {
        background-color: #F9FAFB;
        padding: 1rem;
        border-radius: 8px;
        margin: 1rem 0;
        border-left: 4px solid #2563EB;
    }
    footer {
        margin-top: 3rem;
        color: #6B7280;
        font-size: 0.8rem;
        text-align: center;
    }
    .alert-success {
        padding: 1rem;
        background-color: #ECFDF5;
        border-radius: 8px;
        border-left: 4px solid #10B981;
        margin: 1rem 0;
    }
    .alert-error {
        padding: 1rem;
        background-color: #FEF2F2;
        border-radius: 8px;
        border-left: 4px solid #EF4444;
        margin: 1rem 0;
    }
    .bias-info {
        font-size: 0.9rem;
        line-height: 1.5;
    }
    .number-input-container {
        display: flex;
        align-items: center;
        gap: 10px;
        margin-bottom: 20px;
    }
    .number-input {
        max-width: 120px;
    }
    .divider {
        font-weight: bold;
        font-size: 1.5rem;
        color: #4B5563;
    }
</style>
""", unsafe_allow_html=True)

# App Header
col1, col2 = st.columns([1, 5])
with col1:
    st.markdown("# 🧠")
with col2:
    st.markdown("# Cognitive Biases Explorer")

st.markdown("---")

# Confirmation Bias Tab
st.markdown("## The 2-4-6 Challenge")

# Introduction - Streamlined
intro_col1, intro_col2 = st.columns([3, 2])
with intro_col1:
    st.markdown("""
    ### Can you discover the hidden rule?
    
    In this classic psychology experiment, I have a secret rule that determines whether a sequence of three numbers is valid.
    
    **You know that 2-4-6 follows this rule.**
    
    Your challenge is to figure out what the rule is by proposing your own triplets and seeing if they follow the rule.
    """)
with intro_col2:
    st.image("https://cdn-icons-png.flaticon.com/512/3406/3406828.png", width=150)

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
def follows_rule(a, b, c):
    # The actual rule is: any three ascending numbers
    try:
        a, b, c = float(a), float(b), float(c)
        return a < b < c
    except:
        return False

# Input form for testing with three separate number inputs
if st.session_state.phase == 'testing':
    st.markdown("### Test your triplet")
    
    st.markdown('<div class="number-input-container">', unsafe_allow_html=True)
    col1, col2, col3, col4, col5 = st.columns([2, 0.5, 2, 0.5, 2])
    
    with col1:
        num1 = st.number_input("First number", value=None, placeholder="First", label_visibility="collapsed", key="num1")
    with col2:
        st.markdown('<div class="divider">-</div>', unsafe_allow_html=True)
    with col3:
        num2 = st.number_input("Second number", value=None, placeholder="Second", label_visibility="collapsed", key="num2")
    with col4:
        st.markdown('<div class="divider">-</div>', unsafe_allow_html=True)
    with col5:
        num3 = st.number_input("Third number", value=None, placeholder="Third", label_visibility="collapsed", key="num3")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    test_col1, test_col2 = st.columns([3, 1])
    with test_col2:
        submit_test = st.button("Test this triplet", use_container_width=True)
    
    if submit_test and num1 is not None and num2 is not None and num3 is not None:
        triplet = f"{num1}-{num2}-{num3}"
        result = follows_rule(num1, num2, num3)
        st.session_state.attempts.append((triplet, result))
        
    ready_col1, ready_col2 = st.columns([3, 1])
    with ready_col2:
        ready_to_guess = st.button("I know the rule!", use_container_width=True)
        
    if ready_to_guess:
        st.session_state.phase = 'guessing'
        st.rerun()

# Display previous attempts in a cleaner way
if st.session_state.attempts:
    st.markdown("### Your test results")
    with st.container():
        st.markdown('<div class="results-container">', unsafe_allow_html=True)
        for i, (test, result) in enumerate(st.session_state.attempts, 1):
            st.markdown(f"**Test {i}:** {test} — {'✅ Valid' if result else '❌ Invalid'}")
        st.markdown('</div>', unsafe_allow_html=True)

# Guess form - simplified
if st.session_state.phase == 'guessing':
    st.markdown("### What's your hypothesis?")
    
    guess_col1, guess_col2 = st.columns([3, 1])
    with guess_col1:
        guess = st.text_input("The rule is:", placeholder="Enter your guess", label_visibility="collapsed")
    with guess_col2:
        submit_guess = st.button("Submit", use_container_width=True)
    
    if submit_guess and guess:
        # Check if the guess is close to the correct rule
        correct_rule_keywords = ['ascending', 'increasing', 'greater', 'larger', 'bigger']
        correct_guess = any(keyword in guess.lower() for keyword in correct_rule_keywords)
        
        st.session_state.rule_discovered = correct_guess
        st.session_state.phase = 'feedback'
        st.session_state.user_guess = guess
        st.rerun()

# Feedback phase - better formatting
if st.session_state.phase == 'feedback':
    if st.session_state.rule_discovered:
        st.markdown('<div class="alert-success">', unsafe_allow_html=True)
        st.markdown("### 🎉 You discovered the rule!")
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="alert-error">', unsafe_allow_html=True)
        st.markdown("### Not quite right")
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown(f"""
    ### The Actual Rule
    
    The rule was simply: **any sequence of three numbers in ascending order**.
    
    Your guess was: "{st.session_state.user_guess}"
    """)
    
    insight_col1, insight_col2 = st.columns([3, 1])
    with insight_col1:
        st.markdown("""
        ### The Confirmation Bias
        
        Most people test triplets that would confirm their hypothesis rather than falsify it. This demonstrates **confirmation bias**: our tendency to search for evidence that confirms our existing beliefs while ignoring contradictory information.
        """)
    with insight_col2:
        st.image("https://cdn-icons-png.flaticon.com/512/2867/2867522.png", width=100)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Try again", use_container_width=True):
            st.session_state.attempts = []
            st.session_state.phase = 'testing'
            st.session_state.rule_discovered = False
            st.rerun()
    with col2:
        if st.button("Show testing strategies", use_container_width=True):
            st.session_state.show_hint = not st.session_state.show_hint
            st.rerun()
    
    if st.session_state.show_hint:
        st.info("""
        **Better strategy:** Try to falsify your hypothesis, not confirm it!
        
        For example, if you think the rule is "numbers increasing by 2", test sequences that 
        break this pattern, like 1-3-10 or 1-2-3.
        
        This approach, called "falsificationism", is a cornerstone of science.
        """)

# Restructured expander with cleaner layout
with st.expander("Learn more about confirmation bias"):
    st.markdown('<div class="bias-info">', unsafe_allow_html=True)
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown("""
        ### The Wason 2-4-6 Task
        
        This experiment was developed by psychologist Peter Wason in 1960. It demonstrates how we naturally tend to confirm rather than falsify our hypotheses.
        
        ### Key Findings:
        
        - Only about 20% of people discover the correct rule on their first attempt
        - Most people test examples they expect to follow their hypothesized rule
        - People rarely attempt to test cases that would disprove their theory
        """)
    with col2:
        st.image("https://cdn-icons-png.flaticon.com/512/2682/2682065.png", width=100)

    st.markdown("""
    ### Why Confirmation Bias Happens
    
    1. **Mental Efficiency:** Our brains conserve resources by focusing on information that fits existing models
    2. **Motivated Reasoning:** We prefer being right rather than wrong
    3. **Positive Test Strategy:** We naturally test conditions where we expect positive results
    
    ### Real-world Impacts
    
    - **Science:** Researchers must design experiments to potentially falsify hypotheses
    - **Politics:** People consume news that reinforces existing beliefs
    - **Decision Making:** We overlook contradictory evidence when making choices
    
    ### Overcoming Confirmation Bias
    
    - Actively seek contradictory evidence
    - Consider alternative explanations
    - Collaborate with people who think differently
    - Practice being aware of the bias
    """)
    st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown('<footer>Cognitive Biases Explorer - An educational project</footer>', unsafe_allow_html=True) 