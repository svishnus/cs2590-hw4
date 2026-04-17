import datasets
from datasets import load_dataset
from transformers import AutoTokenizer
from torch.utils.data import DataLoader
from transformers import AutoModelForSequenceClassification
from torch.optim import AdamW
from transformers import get_scheduler
import torch
from tqdm.auto import tqdm
import evaluate
import random
import argparse
from nltk.corpus import wordnet
from nltk import word_tokenize
from nltk.tokenize.treebank import TreebankWordDetokenizer

random.seed(0)


def example_transform(example):
    example["text"] = example["text"].lower()
    return example


### Rough guidelines --- typos
# For typos, you can try to simulate nearest keys on the QWERTY keyboard for some of the letter (e.g. vowels)
# You can randomly select each word with some fixed probability, and replace random letters in that word with one of the
# nearest keys on the keyboard. You can vary the random probablity or which letters to use to achieve the desired accuracy.


### Rough guidelines --- synonym replacement
# For synonyms, use can rely on wordnet (already imported here). Wordnet (https://www.nltk.org/howto/wordnet.html) includes
# something called synsets (which stands for synonymous words) and for each of them, lemmas() should give you a possible synonym word.
# You can randomly select each word with some fixed probability to replace by a synonym.


QWERTY_NEIGHBORS = {
    'q': 'wa', 'w': 'qeas', 'e': 'wrds', 'r': 'etdf', 't': 'ryfg',
    'y': 'tugh', 'u': 'yihj', 'i': 'uojk', 'o': 'ipkl', 'p': 'ol',
    'a': 'qwsz', 's': 'awedxz', 'd': 'serfcx', 'f': 'drtgvc',
    'g': 'ftyhbv', 'h': 'gyujnb', 'j': 'huiknm', 'k': 'jiolm',
    'l': 'kop', 'z': 'asx', 'x': 'zsdc', 'c': 'xdfv', 'v': 'cfgb',
    'b': 'vghn', 'n': 'bhjm', 'm': 'njk',
}


def _synonym(word):
    synsets = wordnet.synsets(word)
    candidates = set()
    for syn in synsets:
        for lemma in syn.lemmas():
            name = lemma.name().replace('_', ' ')
            if name.lower() != word.lower():
                candidates.add(name)
    if candidates:
        return random.choice(list(candidates))
    return word


def _typo(word):
    if len(word) < 2:
        return word
    chars = list(word)
    idx = random.randrange(len(chars))
    c = chars[idx].lower()
    if c in QWERTY_NEIGHBORS:
        repl = random.choice(QWERTY_NEIGHBORS[c])
        chars[idx] = repl.upper() if word[idx].isupper() else repl
    return ''.join(chars)


def custom_transform(example):
    ################################
    ##### YOUR CODE BEGINGS HERE ###

    text = example["text"]
    tokens = word_tokenize(text)
    new_tokens = []
    for tok in tokens:
        if tok.isalpha():
            r = random.random()
            if r < 0.4:
                new_tokens.append(_synonym(tok))
            elif r < 0.7:
                new_tokens.append(_typo(tok))
            else:
                new_tokens.append(tok)
        else:
            new_tokens.append(tok)
    example["text"] = TreebankWordDetokenizer().detokenize(new_tokens)

    ##### YOUR CODE ENDS HERE ######

    return example
