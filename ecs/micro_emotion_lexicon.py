"""
DE-FRAYMED Sovereign Micro-Emotion Lexicon and Affective Embeddings
Derived from Obsidian Micro Emotional Detection Lab (100% offline, zero-cloud, $0.00 compute).
"""

from typing import Dict, List, Set

EMOTION_AXES: List[str] = ['joy', 'sadness', 'anger', 'fear', 'surprise', 'love', 'anxiety']

EMOTION_LEXICON: Dict[str, List[str]] = {'joy': ['happy', 'happiness', 'joyful', 'joy', 'excited', 'excitement', 'grateful', 'gratitude', 'cheerful', 'delighted', 'delight', 'optimistic', 'optimism', 'elated', 'content', 'contentment', 'ecstatic', 'glad', 'upbeat', 'vibrant', 'blessed', 'thrilled', 'thrill', 'wonderful', 'fantastic', 'amazing', 'awesome', 'lovely', 'beautiful', 'bright', 'sunny', 'radiant', 'energetic', 'playful', 'giggly', 'laughing', 'laugh', 'smile', 'smiling', 'euphoric', 'euphoria', 'lucky', 'fortunate', 'proud', 'pride', 'satisfied', 'satisfaction', 'hopeful', 'hope', 'light', 'alive', 'free', 'fun', 'funny', 'haha', 'hehe'], 'sadness': ['sad', 'sadness', 'lonely', 'loneliness', 'empty', 'emptiness', 'tired', 'exhausted', 'exhaustion', 'grief', 'grieving', 'depressed', 'depression', 'hopeless', 'hopelessness', 'disappointed', 'disappointment', 'heartbroken', 'heartbreak', 'gloomy', 'gloom', 'dejected', 'miserable', 'misery', 'tearful', 'tears', 'crying', 'cry', 'weary', 'drained', 'defeated', 'devastated', 'devastation', 'blue', 'down', 'low', 'heavy', 'hollow', 'numb', 'worthless', 'worthlessness', 'despair', 'despairing', 'sorrow', 'sorrowful', 'somber', 'melancholy', 'mourning', 'lost', 'alone', 'isolated', 'isolation', 'hurt', 'hurting'], 'anger': ['angry', 'anger', 'frustrated', 'frustration', 'annoyed', 'annoyance', 'betrayed', 'betrayal', 'furious', 'fury', 'irritated', 'irritation', 'mad', 'enraged', 'rage', 'resentful', 'resentment', 'bitter', 'bitterness', 'hostile', 'hostility', 'aggravated', 'aggravation', 'indignant', 'indignation', 'outraged', 'outrage', 'livid', 'seething', 'pissed', 'offended', 'offense', 'hate', 'hatred', 'despise', 'contempt', 'disgusted', 'disgust', 'jealous', 'jealousy', 'grudging', 'spite', 'vindictive', 'wrath', 'spiteful'], 'fear': ['afraid', 'fear', 'fearful', 'scared', 'terrified', 'terror', 'nervous', 'worried', 'worry', 'overwhelmed', 'overwhelm', 'insecure', 'insecurity', 'dread', 'panic', 'panicked', 'frightened', 'fright', 'apprehensive', 'apprehension', 'uneasy', 'horrified', 'horror', 'trembling', 'shaky', 'vulnerable', 'helpless', 'helplessness', 'threatened', 'threat', 'doubt', 'doubtful', 'uncertain', 'uncertainty', 'alarming', 'alarm', 'risk', 'risky', 'unsafe', 'paranoid'], 'surprise': ['surprised', 'surprise', 'shocked', 'shock', 'amazed', 'amazement', 'astonished', 'astonishment', 'wow', 'unexpected', 'unbelievable', 'stunning', 'stunned', 'bewildered', 'bewilderment', 'awe', 'awestruck', 'speechless', 'mindblown', 'incredible', 'whoa', 'omg', 'wtf', 'curious', 'curiosity', 'startled', 'startling', 'abrupt', 'sudden', 'odd', 'strange', 'weird', 'bizarre', 'unforeseen', 'astonishing'], 'love': ['love', 'loving', 'affection', 'affectionate', 'caring', 'adored', 'adoration', 'compassion', 'compassionate', 'fondness', 'fond', 'warmth', 'warm', 'beloved', 'cherish', 'cherished', 'tenderness', 'tender', 'intimate', 'intimacy', 'devoted', 'devotion', 'kindness', 'kind', 'gentle', 'gentleness', 'heartfelt', 'heartwarming', 'sweet', 'sweetness', 'adore', 'admired', 'admiration', 'connection', 'connected', 'closeness', 'close', 'hugging', 'cuddle', 'cuddly', 'romantic', 'romance', 'passionate', 'passion', 'infatuated', 'infatuation', 'crush', 'loved'], 'anxiety': ['anxious', 'anxiety', 'overthinking', 'stressed', 'stress', 'restless', 'uneasy', 'tense', 'tension', 'nervousness', 'worrying', 'pressure', 'pressured', 'spiraling', 'spiral', 'racing', 'jittery', 'jitters', 'onedge', 'overworked', 'burnt', 'burnout', 'unsettled', 'intrusive', 'rumination', 'ruminating', 'catastrophic', 'catastrophizing', 'sweating', 'heartbeat', 'palpitations', 'insomnia', 'sleepless', 'fidgety', 'edgy', 'wound', 'tight', 'suffocating', 'choking', 'dizzy', 'nauseous', 'panic', 'panicking', 'overwhelm', 'overwhelmed', 'frazzled', 'wired', "can't sleep", 'cant sleep']}

EMOJI_LEXICON: Dict[str, List[str]] = {'\\uD83D\\uDE0A': ['joy'], '\\uD83D\\uDE03': ['joy'], '\\uD83D\\uDE04': ['joy'], '\\uD83E\\uDD70': ['joy', 'love'], '\\uD83D\\uDE01': ['joy'], '\\uD83E\\uDD29': ['joy', 'surprise'], '\\uD83D\\uDE02': ['joy'], '\\uD83E\\uDD17': ['joy', 'love'], '\\uD83D\\uDE22': ['sadness'], '\\uD83D\\uDE2D': ['sadness'], '\\uD83D\\uDE1E': ['sadness'], '\\uD83D\\uDE14': ['sadness'], '\\uD83E\\uDD7A': ['sadness', 'love'], '\\uD83D\\uDC94': ['sadness'], '\\uD83D\\uDE21': ['anger'], '\\uD83E\\uDD2C': ['anger'], '\\uD83D\\uDE24': ['anger'], '\\uD83D\\uDE20': ['anger'], '\\uD83D\\uDE28': ['fear'], '\\uD83D\\uDE30': ['fear', 'anxiety'], '\\uD83D\\uDE31': ['fear', 'surprise'], '\\uD83D\\uDE33': ['fear', 'surprise'], '\\uD83D\\uDE2E': ['surprise'], '\\uD83D\\uDE32': ['surprise'], '\\uD83D\\uDE2F': ['surprise'], '\\uD83E\\uDD2F': ['surprise'], '❤️': ['love'], '\\uD83D\\uDC95': ['love'], '\\uD83D\\uDC96': ['love'], '\\uD83D\\uDC97': ['love'], '\\uD83D\\uDC93': ['love'], '\\uD83D\\uDC9E': ['love'], '\\uD83E\\uDD79': ['love'], '\\uD83D\\uDE2C': ['anxiety'], '\\uD83D\\uDE1F': ['anxiety', 'fear'], '\\uD83D\\uDE25': ['anxiety', 'sadness'], '\\uD83D\\uDE23': ['anxiety'], '\\uD83D\\uDE13': ['anxiety']}

NEGATION_FLIPS: Dict[str, str] = {'joy': 'sadness', 'sadness': 'joy', 'anger': 'love', 'fear': 'joy', 'surprise': 'fear', 'love': 'sadness', 'anxiety': 'joy'}

INTENSIFIERS: Set[str] = set(['very', 'so', 'really', 'extremely', 'super', 'absolutely', 'totally', 'quite', 'incredibly', 'deeply', 'utterly', 'highly', 'soo', 'such'])

NEGATIONS: Set[str] = set(['not', 'no', 'never', 'nothing', 'nowhere', 'none', 'nobody', 'hardly', 'scarcely', 'neither', 'nor'])

SARCASM_TRIGGERS: List[str] = ['yeah right', 'sure thing', 'just great', 'just wonderful', 'oh wonderful', 'as if', 'nice try', 'great job', 'big surprise', 'sure jan', 'yeah sure']

POSITIVE_SENTIMENT_WORDS: Set[str] = set(
    EMOTION_LEXICON.get('joy', []) + EMOTION_LEXICON.get('love', []) + [
        'good', 'great', 'better', 'best', 'fine', 'ok', 'okay', 'nice', 'splendid', 'peace'
    ]
)

NEGATIVE_SENTIMENT_WORDS: Set[str] = set(
    EMOTION_LEXICON.get('sadness', []) + EMOTION_LEXICON.get('anger', []) +
    EMOTION_LEXICON.get('fear', []) + EMOTION_LEXICON.get('anxiety', []) + [
        'bad', 'terrible', 'awful', 'horrible', 'worst', 'hate', 'pain', 'suffering'
    ]
)

STOP_WORDS: Set[str] = {
    'i', 'me', 'my', 'mine', 'you', 'your', 'yours', 'we', 'us', 'our',
    'they', 'them', 'their', 'is', 'am', 'are', 'was', 'were', 'be',
    'been', 'being', 'the', 'a', 'an', 'and', 'or', 'if', 'because',
    'as', 'until', 'while', 'of', 'at', 'by', 'for', 'with', 'about',
    'against', 'between', 'into', 'through', 'during', 'before', 'after',
    'above', 'below', 'to', 'from', 'up', 'down', 'in', 'out', 'on',
    'off', 'over', 'under', 'again', 'further', 'then', 'once', 'here',
    'there', 'when', 'where', 'why', 'how', 'all', 'any', 'both', 'each',
    'few', 'more', 'most', 'other', 'some', 'such', 'only', 'own', 'same',
    'so', 'than', 'too', 'very', 'can', 'will', 'just', 'should', 'now'
}

def build_inverted_lexicon() -> Dict[str, List[str]]:
    inv: Dict[str, List[str]] = {}
    for emo, words in EMOTION_LEXICON.items():
        for w in words:
            wl = w.lower()
            if wl not in inv:
                inv[wl] = []
            if emo not in inv[wl]:
                inv[wl].append(emo)
    for emj, emos in EMOJI_LEXICON.items():
        if emj not in inv:
            inv[emj] = []
        for emo in emos:
            if emo not in inv[emj]:
                inv[emj].append(emo)
    return inv

INVERTED_WORD_MAP: Dict[str, List[str]] = build_inverted_lexicon()
