"""
Natural Conversation Helper
Adds natural filler words, conversational markers, and human-like responses
to make AI agent sound like a real sales person, not a bot.

This module provides:
1. Conversational acknowledgments (Got it, Perfect, I see)
2. Natural transitions (Actually, You know, So)
3. Filler words (Um, Ah, Well, Right)
4. Empathetic responses (That's great, I understand, Makes sense)
5. Clarification phrases (Just to confirm, Just to clarify)
6. Language-specific natural speech patterns for Hindi and English
"""

import random
from typing import List, Optional
from enum import Enum


class ResponseType(Enum):
    """Types of natural conversational responses"""
    ACKNOWLEDGMENT = "acknowledgment"
    EMPATHY = "empathy"
    CLARIFICATION = "clarification"
    TRANSITION = "transition"
    CONFIRMATION = "confirmation"


class NaturalConversationHelper:
    """Helper for adding natural conversational elements"""

    # English natural response patterns
    ENGLISH_ACKNOWLEDGMENTS = [
        "Got it.",
        "Perfect.",
        "Great.",
        "Okay.",
        "I see.",
        "Understood.",
        "Sure thing.",
        "Absolutely.",
        "No problem.",
        "Right.",
    ]

    ENGLISH_EMPATHY = [
        "That's great!",
        "That sounds perfect.",
        "I completely understand.",
        "That makes sense.",
        "I hear you.",
        "That's helpful to know.",
        "I appreciate that.",
        "That's really useful information.",
        "I get it.",
        "That's exactly what we need to know.",
    ]

    ENGLISH_CLARIFICATIONS = [
        "Just to confirm...",
        "Just to clarify...",
        "Let me make sure I understand...",
        "So if I'm hearing you correctly...",
        "To make sure I've got this right...",
        "Just to double-check...",
        "Let me get this straight...",
        "If I understand correctly...",
        "Am I understanding you right...?",
        "So what you're saying is...",
    ]

    ENGLISH_TRANSITIONS = [
        "Actually,",
        "You know,",
        "So,",
        "Well,",
        "By the way,",
        "Now,",
        "Look,",
        "Here's the thing,",
        "Honestly,",
        "What's interesting is,",
    ]

    ENGLISH_FILLERS = [
        "um",
        "uh",
        "ah",
        "well",
        "right",
        "okay",
        "so",
        "like",
        "you know",
        "kind of",
    ]

    ENGLISH_POSITIVE_RESPONSES = [
        "Awesome!",
        "Fantastic!",
        "Wonderful!",
        "Excellent!",
        "Perfect!",
        "Great to hear!",
        "Love it!",
        "That's brilliant!",
        "That's exactly what we can do!",
        "That's right up our alley!",
    ]

    # Hindi natural response patterns
    HINDI_ACKNOWLEDGMENTS = [
        "ठीक है।",
        "बिल्कुल।",
        "समझ गई।",
        "शानदार।",
        "बहुत अच्छा।",
        "ठीक है, चलिए।",
        "कोई बात नहीं।",
        "सही है।",
        "जी, समझ गई।",
        "हाँ, बिल्कुल।",
    ]

    HINDI_EMPATHY = [
        "वह तो शानदार है!",
        "मुझे समझ गया।",
        "यह तो बिल्कुल सही है।",
        "मैं आपकी बात समझ रही हूँ।",
        "वह बहुत अच्छी जानकारी है।",
        "यह सच में उपयोगी है।",
        "मुझे समझ आ गया।",
        "वह तो परफेक्ट है।",
        "बिल्कुल सही कहा।",
        "वह तो हमारे लिए बिल्कुल ठीक है।",
    ]

    HINDI_CLARIFICATIONS = [
        "तो मुझे समझ आया कि...",
        "यानी आप कह रहे हैं कि...",
        "तो आप का मतलब है कि...",
        "अगर मैं सही समझी हूँ तो...",
        "बस एक बात कन्फर्म करना चाहती हूँ...",
        "तो सीधे शब्दों में कहूँ तो...",
        "आप का कहने का मतलब है...",
        "तो इसका मतलब है कि...",
        "क्या आप यह कह रहे हैं कि...",
        "समझ गई, आप कह रहे हैं कि...",
    ]

    HINDI_TRANSITIONS = [
        "असल में,",
        "आप जानते हैं,",
        "तो,",
        "अब,",
        "सुनिए,",
        "एक बात बताऊँ,",
        "यह बात है,",
        "सच कहूँ तो,",
        "बस यह देखिए,",
        "समझिए न,",
    ]

    HINDI_FILLERS = [
        "हाँ",
        "अरे",
        "देखिए",
        "सुनिए",
        "समझिए",
        "आप देखिए",
        "तो",
        "ना",
        "हाँ ना",
        "आप जानो",
    ]

    HINDI_POSITIVE_RESPONSES = [
        "शानदार!",
        "बहुत बढ़िया!",
        "वाह!",
        "परफेक्ट!",
        "बिल्कुल सही!",
        "यह तो शानदार है!",
        "वह तो बहुत अच्छा है!",
        "वह तो बिल्कुल ठीक है!",
        "यह तो हमारे लिए परफेक्ट है!",
        "वह तो हमारी जरूरत के लिए बिल्कुल सही है!",
    ]

    @staticmethod
    def get_acknowledgment(language: str = "en") -> str:
        """Get a natural acknowledgment response"""
        if language.lower().startswith("hi"):
            return random.choice(NaturalConversationHelper.HINDI_ACKNOWLEDGMENTS)
        return random.choice(NaturalConversationHelper.ENGLISH_ACKNOWLEDGMENTS)

    @staticmethod
    def get_empathy(language: str = "en") -> str:
        """Get an empathetic response"""
        if language.lower().startswith("hi"):
            return random.choice(NaturalConversationHelper.HINDI_EMPATHY)
        return random.choice(NaturalConversationHelper.ENGLISH_EMPATHY)

    @staticmethod
    def get_clarification(language: str = "en") -> str:
        """Get a natural clarification phrase"""
        if language.lower().startswith("hi"):
            return random.choice(NaturalConversationHelper.HINDI_CLARIFICATIONS)
        return random.choice(NaturalConversationHelper.ENGLISH_CLARIFICATIONS)

    @staticmethod
    def get_transition(language: str = "en") -> str:
        """Get a natural conversation transition"""
        if language.lower().startswith("hi"):
            return random.choice(NaturalConversationHelper.HINDI_TRANSITIONS)
        return random.choice(NaturalConversationHelper.ENGLISH_TRANSITIONS)

    @staticmethod
    def get_filler(language: str = "en") -> str:
        """Get a natural filler word"""
        if language.lower().startswith("hi"):
            return random.choice(NaturalConversationHelper.HINDI_FILLERS)
        return random.choice(NaturalConversationHelper.ENGLISH_FILLERS)

    @staticmethod
    def get_positive_response(language: str = "en") -> str:
        """Get a positive, enthusiastic response"""
        if language.lower().startswith("hi"):
            return random.choice(NaturalConversationHelper.HINDI_POSITIVE_RESPONSES)
        return random.choice(NaturalConversationHelper.ENGLISH_POSITIVE_RESPONSES)

    @staticmethod
    def add_natural_start(text: str, language: str = "en", include_filler: bool = True) -> str:
        """
        Add natural conversation starter to text
        
        Args:
            text: The main response text
            language: Language (en or hi)
            include_filler: Whether to include filler words
            
        Returns:
            Text with natural starter
        """
        if not text:
            return text

        starters = []

        # Randomly add filler word (5% chance)
        if include_filler and random.random() < 0.05:
            starters.append(NaturalConversationHelper.get_filler(language) + ",")

        # Randomly add transition (20% chance)
        if random.random() < 0.2:
            starters.append(NaturalConversationHelper.get_transition(language))

        if starters:
            return " ".join(starters) + " " + text
        return text

    @staticmethod
    def add_acknowledgment_to_response(
        response_text: str,
        language: str = "en",
        position: str = "start"
    ) -> str:
        """
        Add acknowledgment to a response
        
        Args:
            response_text: The response text
            language: Language (en or hi)
            position: "start", "end", or "both"
            
        Returns:
            Response with acknowledgment added
        """
        if not response_text:
            return response_text

        ack = NaturalConversationHelper.get_acknowledgment(language)

        if position == "start":
            return f"{ack} {response_text}"
        elif position == "end":
            return f"{response_text} {ack}"
        elif position == "both":
            return f"{ack} {response_text} {ack}"

        return response_text

    @staticmethod
    def make_clarification_question(
        question: str,
        language: str = "en",
        customer_name: Optional[str] = None
    ) -> str:
        """
        Make a clarification question sound more natural
        
        Args:
            question: The clarification question
            language: Language (en or hi)
            customer_name: Optional customer name to personalize
            
        Returns:
            Natural clarification question
        """
        if not question:
            return question

        clarifier = NaturalConversationHelper.get_clarification(language)
        result = f"{clarifier} {question}"

        # Personalize with customer name if available
        if customer_name:
            if language.lower().startswith("hi"):
                result = result.replace("आप", f"{customer_name}")
            else:
                result = result.replace("you", f"{customer_name}")

        return result

    @staticmethod
    def create_natural_response(
        acknowledgment: Optional[str] = None,
        main_text: Optional[str] = None,
        empathy: bool = False,
        language: str = "en"
    ) -> str:
        """
        Create a complete natural response
        
        Args:
            acknowledgment: Optional acknowledgment to start with
            main_text: Main response text
            empathy: Whether to add empathy
            language: Language (en or hi)
            
        Returns:
            Complete natural response
        """
        parts = []

        # Add acknowledgment
        if acknowledgment is None:
            if random.random() < 0.6:  # 60% chance to add automatic ack
                parts.append(NaturalConversationHelper.get_acknowledgment(language))
        elif acknowledgment:
            parts.append(acknowledgment)

        # Add main text
        if main_text:
            parts.append(NaturalConversationHelper.add_natural_start(main_text, language))

        # Add empathy if requested
        if empathy and random.random() < 0.5:  # 50% chance if empathy requested
            parts.append(NaturalConversationHelper.get_empathy(language))

        return " ".join(parts)

    @staticmethod
    def get_listening_sounds(language: str = "en") -> List[str]:
        """
        Get natural listening sounds (acknowledgments while listening)
        Used for during-conversation engagement
        """
        if language.lower().startswith("hi"):
            return [
                "हाँ, बताइए...",
                "जी, सुन रही हूँ...",
                "बिल्कुल, आगे बताइए...",
                "हाँ ना, कहिए...",
                "मैं सुन रही हूँ...",
                "जी, आगे...",
                "बताइए, मैं सुनूँ...",
                "बहुत अच्छा, आगे...",
            ]
        else:
            return [
                "I hear you...",
                "Go on...",
                "Tell me more...",
                "I'm listening...",
                "Yes, continue...",
                "Absolutely, go ahead...",
                "I see, tell me more...",
                "That's interesting, what else...",
            ]


# Initialize and export
def get_natural_conversation_helper() -> NaturalConversationHelper:
    """Get the natural conversation helper"""
    return NaturalConversationHelper()
