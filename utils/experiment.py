"""
Module containing the base Experiment class for all cognitive bias experiments.
"""
import streamlit as st
from abc import ABC, abstractmethod

class Experiment(ABC):
    """
    Abstract base class for all cognitive bias experiments.
    Experiments should inherit from this class and implement the required methods.
    """
    
    def __init__(self, prefix):
        """
        Initialize the experiment with a session state prefix to avoid conflicts.
        
        Args:
            prefix (str): Prefix for session state variables to avoid naming conflicts.
        """
        self.prefix = prefix
        self.initialize_session_state()
    
    @abstractmethod
    def initialize_session_state(self):
        """
        Initialize any session state variables needed for this experiment.
        Must be implemented by subclasses.
        """
        pass
    
    @abstractmethod
    def render(self):
        """
        Render the experiment UI.
        Must be implemented by subclasses.
        """
        pass
    
    def get_state(self, key):
        """
        Get a session state variable with the experiment's prefix.
        
        Args:
            key (str): The session state variable name without prefix.
            
        Returns:
            The value of the session state variable.
        """
        full_key = f"{self.prefix}_{key}"
        return st.session_state.get(full_key)
    
    def set_state(self, key, value):
        """
        Set a session state variable with the experiment's prefix.
        
        Args:
            key (str): The session state variable name without prefix.
            value: The value to set.
        """
        full_key = f"{self.prefix}_{key}"
        st.session_state[full_key] = value
    
    def has_state(self, key):
        """
        Check if a session state variable exists.
        
        Args:
            key (str): The session state variable name without prefix.
            
        Returns:
            bool: True if the variable exists in session state.
        """
        full_key = f"{self.prefix}_{key}"
        return full_key in st.session_state
    
    def create_key(self, key):
        """
        Create a unique key for Streamlit components based on the experiment prefix.
        
        Args:
            key (str): The component key without prefix.
            
        Returns:
            str: The full key with prefix.
        """
        return f"{self.prefix}_{key}" 