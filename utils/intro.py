"""
Module for the introduction page content.
"""
import streamlit as st

def show_introduction():
    """
    Display the introduction tab content.
    """
    st.markdown("## Discover How Your Mind Really Works")
    
    # Introduction with two columns
    intro_col1, intro_col2 = st.columns([3, 2])
    with intro_col1:
        st.markdown("""        
        **Cognitive biases** are systematic patterns of deviation from norm or rationality in judgment. 
        They represent the brain's attempt to simplify information processing through rules of thumb that 
        can sometimes lead to irrational decisions and judgments.
        """)
    with intro_col2:
        st.image("https://cdn-icons-png.flaticon.com/512/2682/2682065.png", width=200)

    # Types of biases section
    st.markdown("### Types of Cognitive Biases")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        #### 🧠 Intellectual
        Systematic patterns of deviation from rational judgment
        - Anchoring bias
        - Availability heuristic
        - Sunk cost fallacy
        """)
    with col2:
        st.markdown("""
        #### 👥 Social
        Ingrained predispositions that influence how individuals interact
        - In-group favoritism
        - Attribution bias
        - Halo effect
        """)
    with col3:
        st.markdown("""
        #### 🔍 Emotional
        Behavioral tendencies influenced by emotions
        - Confirmation bias
        - Hindsight bias
        - False consensus effect
        """)
    
    # Chart section - CBI Profile
    st.markdown("### Your Cognitive Bias Profile")
    
    # Display the EIS profile chart
    st.image("CBI_Profile.png", caption="Your Personalized Cognitive Bias Profile - ©CBI Research")

    # CTA Section
    st.markdown('<div class="profile-card">', unsafe_allow_html=True)
    cta_col1, cta_col2 = st.columns([3, 1])
    with cta_col1:
        st.markdown("""
        ### Discover Your Personal Bias Profile
        Take the CBI Test to uncover your specific cognitive bias tendencies and receive a personalized report.
        """)
    with cta_col2:
        st.image("https://cdn-icons-png.flaticon.com/512/3406/3406828.png", width=150)
    
    st.markdown("""
    <a href="https://james4cbinsights.gumroad.com/l/guslfz" target="_blank" class="cta-button">
        Take the CBI Test Now
    </a>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Why this matters section
    st.markdown("### Why Understanding Cognitive Biases Matters")
    
    st.markdown("""
    In today's world of information overload, understanding cognitive biases is more important than ever:
    
    - **Better Decision Making**: Recognize when biases might be affecting your choices
    - **Improved Relationships**: Understand why others think differently than you
    - **Critical Thinking**: Develop better analytical skills to evaluate claims
    - **Personal Growth**: Build self-awareness and emotional intelligence
    """)
    
    # Featured experiments section
    st.markdown("### Experiments That Reveal How Your Mind Works")
    
    st.markdown('<div class="feature-grid">', unsafe_allow_html=True)
    st.markdown("""
    <div class="feature-item">
        <h4>🔍 Confirmation Bias</h4>
        <p>Discover how our tendency to seek confirming evidence affects our reasoning through the classic 2-4-6 task.</p>
    </div>
    <div class="feature-item">
        <h4>🃏 Anchoring Effect</h4>
        <p>See how initial information dramatically influences subsequent judgments (coming soon).</p>
    </div>
    <div class="feature-item">
        <h4>👥 Group Conformity</h4>
        <p>Experience how social pressure can change our perceptions and decisions (coming soon).</p>
    </div>
    <div class="feature-item">
        <h4>🧩 Framing Effect</h4>
        <p>Learn how the way information is presented affects our choices (coming soon).</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True) 