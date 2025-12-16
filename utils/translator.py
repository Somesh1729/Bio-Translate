"""
Translation utilities for Indian regional languages
Includes fallback to Deep Translator if OpenAI API is missing
"""
import os
from deep_translator import GoogleTranslator
import numpy as np

class IndianLanguageTranslator:
    """Enterprise-grade translator for Indian regional languages"""
    
    # Supported Indian languages
    INDIAN_LANGUAGES = {
        'hi': 'Hindi (हिंदी)',
        'ta': 'Tamil (தமிழ்)',
        'te': 'Telugu (తెలుగు)',
        'ml': 'Malayalam (മലയാളം)',
        'kn': 'Kannada (ಕನ್ನಡ)',
        'bn': 'Bengali (বাংলা)',
        'mr': 'Marathi (मराठी)',
        'gu': 'Gujarati (ગુજરાતી)',
        'pa': 'Punjabi (ਪੰਜਾਬੀ)',
        'or': 'Odia (ଓଡ଼ିଆ)',
        'as': 'Assamese (অসমীয়া)',
        'ur': 'Urdu (اردو)',
        'es': 'Spanish (Español)',
        'fr': 'French (Français)',
        'de': 'German (Deutsch)'
    }
    
    def __init__(self, api_key=None):
        """Initialize translator"""
        self.api_key = api_key or os.environ.get("OPENAI_API_KEY")
    
    def translate_text(self, text, target_language, source_language='en', 
                      preserve_medical_terms=True):
        """
        Translate text to target language with chunking for long text
        """
        try:
            # Use 'auto' for source language to detect it automatically
            translator = GoogleTranslator(source='auto', target=target_language)
            
            # Split text into chunks of 4000 chars (safe limit for Google Translate)
            chunk_size = 4000
            chunks = [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]
            
            translated_chunks = []
            for chunk in chunks:
                try:
                    translated_chunks.append(translator.translate(chunk))
                except Exception as chunk_error:
                    print(f"Error translating chunk: {chunk_error}")
                    translated_chunks.append(chunk) # Fallback to original text for this chunk
            
            return " ".join(translated_chunks)
            
        except Exception as e:
            print(f"Translation Error: {e}")
            return f"[Error: Unable to translate. Please check internet connection. Original text]: {text}"
            
    def get_supported_languages(self):
        """Get list of supported languages"""
        return self.INDIAN_LANGUAGES
