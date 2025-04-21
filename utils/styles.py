"""
Module for CSS styling used throughout the application.
"""

def load_css():
    """
    Returns the CSS styles used throughout the application.
    """
    return """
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
    .card {
        background-color: white;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin-bottom: 20px;
    }
    .profile-card {
        background-color: #F0F9FF;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin-top: 20px;
        margin-bottom: 20px;
        border-left: 4px solid #0EA5E9;
    }
    .feature-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 15px;
        margin-top: 20px;
    }
    .feature-item {
        background-color: #F9FAFB;
        padding: 15px;
        border-radius: 8px;
        border-left: 3px solid #2563EB;
    }
    .cta-button {
        background-color: #0EA5E9;
        color: white;
        border-radius: 4px;
        padding: 0.75rem 1.5rem;
        border: none;
        font-weight: 600;
        text-align: center;
        text-decoration: none;
        display: inline-block;
        margin-top: 15px;
        margin-bottom: 15px;
    }
    .cta-button:hover {
        background-color: #0284C7;
    }
    .chart-container {
        margin-top: 15px;
        margin-bottom: 15px;
        display: flex;
        justify-content: center;
    }
</style>
""" 