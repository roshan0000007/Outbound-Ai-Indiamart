"""
Language-Specific Response Patterns
Provides natural, contextual response patterns for English (Indian) and Hindi
to make the AI agent sound like a real, natural sales person.

This includes:
- Context-aware acknowledgments based on what customer said
- Natural question reformulations
- Empathetic validation responses
- Language-appropriate pauses and transitions
- Realistic sales agent speaking patterns
"""

from typing import Dict, List, Optional
from enum import Enum
import random


class ContextType(Enum):
    """Types of customer responses requiring contextual replies"""
    POSITIVE = "positive"      # Customer interested, excited
    HESITANT = "hesitant"      # Customer uncertain, cautious
    INFORMATIVE = "informative"  # Customer providing direct info
    CLARIFICATION = "clarification"  # Customer asking for clarification
    OBJECTION = "objection"    # Customer raising concern
    AGREEMENT = "agreement"    # Customer agreeing


class LanguageResponsePatterns:
    """Context-aware response patterns for natural conversations"""

    # English (Indian) response patterns
    ENGLISH_POSITIVE_REACTIONS = [
        "That's wonderful!",
        "That sounds perfect for us!",
        "Great choice!",
        "I'm excited to help with that!",
        "That's exactly what we can do!",
        "Fantastic! That's right up our alley!",
        "That's brilliant!",
        "Perfect! We specialize in that!",
    ]

    ENGLISH_INFORMATIVE_ACKNOWLEDGMENTS = [
        "Got it, so {detail}. That's really helpful.",
        "Understood - {detail}. Perfect, I've noted that.",
        "Thank you for that. So {detail}, right?",
        "Great information. So {detail}.",
        "I see. So {detail}. That helps us understand better.",
    ]

    ENGLISH_HESITANT_RESPONSES = [
        "I completely understand your situation.",
        "That's a fair concern. Let me explain how we can help.",
        "I hear you. Many of our clients had similar questions.",
        "That's a valid point. Here's what we typically do...",
        "I understand your hesitation. Let me help clarify.",
    ]

    ENGLISH_CLARIFICATION_OFFERINGS = [
        "Let me break that down for you...",
        "Sure, let me explain that better...",
        "Of course, here's how that works...",
        "Great question. Let me clarify...",
        "Absolutely. Let me give you more details...",
    ]

    ENGLISH_NEXT_QUESTION_BRIDGES = [
        "Now, let me ask you about {next_topic}...",
        "That's really helpful. Quick question about {next_topic}...",
        "Perfect. Now, regarding {next_topic}...",
        "Great, got that noted. Can I ask about {next_topic}?",
        "Wonderful. Just so I understand better, {next_topic}...",
    ]

    ENGLISH_CONFIRMATION_PATTERNS = [
        "So just to confirm, {summary}. Have I got that right?",
        "Let me read that back - {summary}. Is that correct?",
        "Just to make sure I understand - {summary}. Right?",
        "Perfect. So to summarize - {summary}. Correct?",
        "Great! So {summary}. Am I understanding you correctly?",
    ]

    # Hindi response patterns
    HINDI_POSITIVE_REACTIONS = [
        "बहुत शानदार है!",
        "वह तो परफेक्ट है हमारे लिए!",
        "बहुत अच्छी पसंद!",
        "मैं मदद करने के लिए बहुत उत्सुक हूँ!",
        "वह तो बिल्कुल हमारे लिए सही है!",
        "शानदार! वह तो हमारी स्पेशलिटी है!",
        "परफेक्ट! हम यह काम बहुत अच्छे से करते हैं!",
    ]

    HINDI_INFORMATIVE_ACKNOWLEDGMENTS = [
        "ठीक है, तो {detail}। वह तो बहुत अच्छी जानकारी है।",
        "समझ गई - {detail}। परफेक्ट, मैंने नोट कर लिया।",
        "धन्यवाद इस जानकारी के लिए। तो {detail}, सही है?",
        "बहुत अच्छी जानकारी। तो {detail}।",
        "मैं समझ गई। तो {detail}। यह हमें बेहतर समझने में मदद करता है।",
    ]

    HINDI_HESITANT_RESPONSES = [
        "मैं आपकी स्थिति को पूरी तरह समझती हूँ।",
        "वह एक सही सवाल है। मुझे समझाने दीजिए कि हम कैसे मदद कर सकते हैं।",
        "मैं समझती हूँ। बहुत सारे हमारे क्लाइंट्स को भी ऐसी ही जिज्ञासा होती है।",
        "वह एक सही बात है। आम तौर पर हम यह करते हैं...",
        "मैं आपके सवाल को समझती हूँ। आइए स्पष्ट करते हैं।",
    ]

    HINDI_CLARIFICATION_OFFERINGS = [
        "मुझे इसे समझाने दीजिए...",
        "बिल्कुल, मुझे और विस्तार से बताने दीजिए...",
        "जी, यह कैसे काम करता है इसे समझाता हूँ...",
        "बहुत अच्छा सवाल। आइए स्पष्ट करते हैं...",
        "बिल्कुल। मुझे और डिटेल्स देने दीजिए...",
    ]

    HINDI_NEXT_QUESTION_BRIDGES = [
        "अब, {next_topic} के बारे में आइए...",
        "वह तो बहुत अच्छी जानकारी है। एक सवाल {next_topic} के बारे में...",
        "परफेक्ट। अब, {next_topic} के बारे में...",
        "शानदार, नोट कर लिया। क्या मैं {next_topic} के बारे में पूछ सकती हूँ?",
        "बहुत अच्छा। बस बेहतर समझने के लिए, {next_topic}...",
    ]

    HINDI_CONFIRMATION_PATTERNS = [
        "तो बस कन्फर्म करने के लिए, {summary}। क्या मैं सही समझी हूँ?",
        "मुझे दोबारा बता दूँ - {summary}। क्या यह सही है?",
        "बस समझने के लिए - {summary}। सही है?",
        "परफेक्ट। तो सारांश में - {summary}। सही है?",
        "शानदार! तो {summary}। मैं सही समझी हूँ?",
    ]

    @staticmethod
    def get_positive_reaction(language: str = "en") -> str:
        """Get a positive reaction to show enthusiasm"""
        if language.lower().startswith("hi"):
            return random.choice(LanguageResponsePatterns.HINDI_POSITIVE_REACTIONS)
        return random.choice(LanguageResponsePatterns.ENGLISH_POSITIVE_REACTIONS)

    @staticmethod
    def acknowledge_with_detail(
        detail_summary: str,
        language: str = "en"
    ) -> str:
        """Create an acknowledgment that incorporates the customer's detail"""
        if language.lower().startswith("hi"):
            template = random.choice(LanguageResponsePatterns.HINDI_INFORMATIVE_ACKNOWLEDGMENTS)
        else:
            template = random.choice(LanguageResponsePatterns.ENGLISH_INFORMATIVE_ACKNOWLEDGMENTS)
        
        return template.format(detail=detail_summary)

    @staticmethod
    def respond_to_hesitation(language: str = "en") -> str:
        """Create a supportive response to hesitation or concern"""
        if language.lower().startswith("hi"):
            return random.choice(LanguageResponsePatterns.HINDI_HESITANT_RESPONSES)
        return random.choice(LanguageResponsePatterns.ENGLISH_HESITANT_RESPONSES)

    @staticmethod
    def offer_clarification(language: str = "en") -> str:
        """Offer to clarify something for the customer"""
        if language.lower().startswith("hi"):
            return random.choice(LanguageResponsePatterns.HINDI_CLARIFICATION_OFFERINGS)
        return random.choice(LanguageResponsePatterns.ENGLISH_CLARIFICATION_OFFERINGS)

    @staticmethod
    def bridge_to_next_question(
        next_topic: str,
        language: str = "en"
    ) -> str:
        """Create a natural bridge to the next question"""
        if language.lower().startswith("hi"):
            template = random.choice(LanguageResponsePatterns.HINDI_NEXT_QUESTION_BRIDGES)
        else:
            template = random.choice(LanguageResponsePatterns.ENGLISH_NEXT_QUESTION_BRIDGES)
        
        return template.format(next_topic=next_topic)

    @staticmethod
    def confirm_understanding(
        summary: str,
        language: str = "en"
    ) -> str:
        """Create a confirmation statement"""
        if language.lower().startswith("hi"):
            template = random.choice(LanguageResponsePatterns.HINDI_CONFIRMATION_PATTERNS)
        else:
            template = random.choice(LanguageResponsePatterns.ENGLISH_CONFIRMATION_PATTERNS)
        
        return template.format(summary=summary)

    @staticmethod
    def create_context_aware_response(
        context: ContextType,
        language: str = "en",
        detail: Optional[str] = None,
        next_topic: Optional[str] = None,
    ) -> str:
        """
        Create a response based on context and conversation flow
        
        Args:
            context: Type of response needed
            language: Language to respond in
            detail: Optional detail to incorporate
            next_topic: Optional next topic to transition to
            
        Returns:
            Appropriate contextual response
        """
        if context == ContextType.POSITIVE:
            response = LanguageResponsePatterns.get_positive_reaction(language)
        elif context == ContextType.HESITANT:
            response = LanguageResponsePatterns.respond_to_hesitation(language)
        elif context == ContextType.CLARIFICATION:
            response = LanguageResponsePatterns.offer_clarification(language)
        elif context == ContextType.INFORMATIVE and detail:
            response = LanguageResponsePatterns.acknowledge_with_detail(detail, language)
        else:
            response = "Got it, thank you!" if language.lower().startswith("en") else "समझ गई, धन्यवाद!"

        # Add topic bridge if provided
        if next_topic:
            bridge = LanguageResponsePatterns.bridge_to_next_question(next_topic, language)
            response = f"{response} {bridge}"

        return response


# Language-specific natural pause markers
ENGLISH_PAUSE_MARKERS = [
    "Let me just check that...",
    "One moment...",
    "Let me see...",
    "Hold on...",
    "Just a second...",
]

HINDI_PAUSE_MARKERS = [
    "मुझे एक सेकंड दीजिए...",
    "बस एक मिनट...",
    "देखते हैं...",
    "थोड़ा सा इंतज़ार करिए...",
    "एक सेकंड...",
]


def get_pause_marker(language: str = "en") -> str:
    """Get a natural pause marker for the language"""
    if language.lower().startswith("hi"):
        return random.choice(HINDI_PAUSE_MARKERS)
    return random.choice(ENGLISH_PAUSE_MARKERS)


# Language-specific gratitude expressions
ENGLISH_GRATITUDE = [
    "Thank you so much for that information!",
    "I really appreciate that!",
    "That's very helpful, thank you!",
    "Thank you for explaining that!",
    "I'm grateful for that detail!",
]

HINDI_GRATITUDE = [
    "इस जानकारी के लिए बहुत-बहुत धन्यवाद!",
    "मैं इस बात की सराहना करती हूँ!",
    "यह बहुत उपयोगी है, धन्यवाद!",
    "इसे समझाने के लिए धन्यवाद!",
    "मैं इस विवरण के लिए आभारी हूँ!",
]


def get_gratitude_expression(language: str = "en") -> str:
    """Get a natural gratitude expression"""
    if language.lower().startswith("hi"):
        return random.choice(HINDI_GRATITUDE)
    return random.choice(ENGLISH_GRATITUDE)


# Personalization patterns
ENGLISH_PERSONALIZATION = [
    "I'd love to help you with that, {name}.",
    "{name}, that's a great approach.",
    "Thank you, {name}. I understand.",
    "{name}, I appreciate you sharing that.",
]

HINDI_PERSONALIZATION = [
    "{name}, मैं आपको इसमें मदद करना चाहती हूँ।",
    "{name}, वह तो एक शानदार तरीका है।",
    "धन्यवाद, {name}। मैं समझ गई।",
    "{name}, मैं आपकी जानकारी की सराहना करती हूँ।",
]


def personalize_response(
    response: str,
    customer_name: Optional[str] = None,
    language: str = "en"
) -> str:
    """Add personalization with customer name if available"""
    if not customer_name:
        return response

    if language.lower().startswith("hi"):
        pattern = random.choice(HINDI_PERSONALIZATION)
    else:
        pattern = random.choice(ENGLISH_PERSONALIZATION)

    personalized = pattern.format(name=customer_name)
    return f"{personalized} {response}"


def get_language_response_patterns() -> LanguageResponsePatterns:
    """Get the language response patterns helper"""
    return LanguageResponsePatterns()
