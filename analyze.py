"""
MACS 30121: Analyzing Election Tweets

Matthew Martinez

Analyze module

Functions to analyze tweets. 
"""

import unicodedata
import sys

from basic_algorithms import find_top_k, find_min_count, find_salient

##################### DO NOT MODIFY THIS CODE #####################

def keep_chr(ch):
    '''
    Find all characters that are classifed as punctuation in Unicode
    (except #, @, &) and combine them into a single string.
    '''
    return unicodedata.category(ch).startswith('P') and \
        (ch not in ("#", "@", "&"))

PUNCTUATION = " ".join([chr(i) for i in range(sys.maxunicode)
                        if keep_chr(chr(i))])

# When processing tweets, ignore these words
STOP_WORDS = ["a", "an", "the", "this", "that", "of", "for", "or",
              "and", "on", "to", "be", "if", "we", "you", "in", "is",
              "at", "it", "rt", "mt", "with"]

# When processing tweets, words w/ a prefix that appears in this list
# should be ignored.
STOP_PREFIXES = ("@", "#", "http", "&amp")


#####################  MODIFY THIS CODE #####################


############## Part 2 ##############

def extract_entities(tweets, entity_desc):
    """
    Extract the specific values from a list of dictionaries as a list of lists

    Inputs:
      tweets: a list of tweets
      entity_desc: a triple such as ("hashtags", "text", True), 
      ("user_mentions", "screen_name", False), etc.
    
    Returns:
      a list of lists of values 
    """

    entities_lst = []
    entity_type, sub_key, case_sensative = entity_desc
    
    for tweet in tweets: 
        for entity in tweet["entities"][entity_type]:
            if case_sensative:
                entities_lst.append(entity[sub_key])
            else:
                entities_lst.append(entity[sub_key].lower())

    return entities_lst


# Task 2.1
def find_top_k_entities(tweets, entity_desc, k):
    '''
    Find the k most frequently occuring entitites.

    Inputs:
        tweets: a list of tweets
        entity_desc: a triple such as ("hashtags", "text", True),
          ("user_mentions", "screen_name", False), etc.
        k: integer

    Returns: list of entities
    '''
    
    return find_top_k(extract_entities(tweets, entity_desc), k)


# Task 2.2
def find_min_count_entities(tweets, entity_desc, min_count):
    '''
    Find the entitites that occur at least min_count times.

    Inputs:
        tweets: a list of tweets
        entity_desc: a triple such as ("hashtags", "text", True),
          ("user_mentions", "screen_name", False), etc.
        min_count: integer

    Returns: set of entities
    '''
    
    return find_min_count(extract_entities(tweets, entity_desc), min_count)


############## Part 3 ##############

# Pre-processing step and representing n-grams

def extract_and_clean(tweets, case_sensative):
    """
    Extract and clean the abridged text from the list of tweets

    Inputs:
      tweets: a list of tweets
      case_sensitive: boolean
    
    Returns:
      list of lists of the cleaned abridged text parsed into individual words
    """

    clean_tweets = []

    for tweet in tweets:
        # iterate through the list of tweets 
        if case_sensative:
            clean_txt = []
            words = tweet["abridged_text"].split()
            # split the words within the abridged text along the whitespace
            for word in words:
                word = word.strip(PUNCTUATION)
                # strip the punctuation from each parsed word
                if word != "":
                    clean_txt.append(word)
                    # add any word that's not an empty string to a new list
            clean_tweets.append(clean_txt)
            # append this list to another list to maintain list of lists 
            # structure
        else:
            # follower the same process as above but not make all the letters 
            # lowercase
            clean_txt = []
            words = tweet["abridged_text"].lower().split()
            for word in words:
                word = word.strip(PUNCTUATION)
                if word != "":
                    clean_txt.append(word)
            clean_tweets.append(clean_txt)

    return clean_tweets


def remove_stop_words(clean):
    """
    Remove all the stop words from a list of lists of words

    Inputs:
      clean: list of lists of words (str)
    
    Returns:
      list of lists of words (str), without stop words
    """

    cleaner_txt = []
    
    for tweet in clean:
        no_stop_words = []
        for word in tweet:
            if word not in STOP_WORDS:
                no_stop_words.append(word)
        cleaner_txt.append(no_stop_words)

    return cleaner_txt


def remove_stop_prefixes(clean):
    """
    Remove all the stop prefixes from a list of lists of words

    Inputs:
      clean: list of lists of words (str)
    
    Returns:
      list of lists of words (str), without stop prefixes
    """

    cleaner_txt = []
    
    for tweet in clean:
        no_stop_prefixes = []
        for word in tweet:
            if word.startswith(STOP_PREFIXES) == False:
                no_stop_prefixes.append(word)
        cleaner_txt.append(no_stop_prefixes)

    return cleaner_txt


def make_n_grams(clean, n):
    """
    Make n-grams of size n given a list of lists of cleaned words

    Inputs: 
      clean: list of lists of cleaned words
      n: length of the n-gram

    Returns:
      list of lists of n-grams of length n
    """

    n_grams = []

    for tweet in clean:
        grams_lst = []
        # I think I should use enumerate here but I'm not sure how to change
        # the ending index
        for i in range(len(tweet) - n + 1):
            grams_lst.append(tuple(tweet[i:i + n]))
        n_grams.append(grams_lst)

    return n_grams


# Task 3.1
def find_top_k_ngrams(tweets, n, case_sensitive, k):
    '''
    Find k most frequently occurring n-grams.

    Inputs:
        tweets: a list of tweets
        n: integer
        case_sensitive: boolean
        k: integer

    Returns: list of n-grams
    '''

    output = []
    
    input = make_n_grams(
        remove_stop_prefixes(
            remove_stop_words(
                extract_and_clean(tweets, case_sensitive))), n)

    for tweet in input:
        output.extend(tweet)

    return find_top_k(output, k)


# Task 3.2
def find_min_count_ngrams(tweets, n, case_sensitive, min_count):
    '''
    Find n-grams that occur at least min_count times.

    Inputs:
        tweets: a list of tweets
        n: integer
        case_sensitive: boolean
        min_count: integer

    Returns: set of n-grams
    '''

    output = []

    input = make_n_grams(
        remove_stop_prefixes(
            remove_stop_words(
                extract_and_clean(tweets, case_sensitive))), n)

    for tweet in input:
        output.extend(tweet)
    
    return find_min_count(output, min_count)


# Task 3.3
def find_salient_ngrams(tweets, n, case_sensitive, threshold):
    '''
    Find the salient n-grams for each tweet.

    Inputs:
        tweets: a list of tweets
        n: integer
        case_sensitive: boolean
        threshold: float

    Returns: list of sets of strings
    '''

    return find_salient(
        make_n_grams(
            remove_stop_prefixes(
                extract_and_clean(tweets, case_sensitive)), n), threshold)
