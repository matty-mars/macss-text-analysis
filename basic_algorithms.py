"""
MACS 30121: Analyzing Election Tweets

Matthew Martinez

Basic algorithms module

Algorithms for efficiently counting and sorting distinct 'entities',
or unique values, are widely used in data analysis.
"""

import math
from util import sort_count_pairs

# Task 1.1
def count_tokens(tokens):
    '''
    Counts each distinct token (entity) in a list of tokens.

    Inputs:
        tokens: list of tokens (must be immutable)

    Returns: dictionary that maps tokens to counts
    '''

    td = {}

    for token in tokens:
        td[token] = td.get(token, 0) + 1

    return td


# Task 1.2
def find_top_k(tokens, k):
    '''
    Find the k most frequently occuring tokens.

    Inputs:
        tokens: list of tokens (must be immutable)
        k: a non-negative integer

    Returns: list of the top k tokens ordered by count.
    '''

    #Error checking (DO NOT MODIFY)
    if k < 0:
        raise ValueError("In find_top_k, k must be a non-negative integer")

    dt = count_tokens(tokens)

    tkn_cnt = []

    for token, count in dt.items():
        tkn_cnt.append((token, count))

    tkn_cnt = sort_count_pairs(tkn_cnt)
    final_cnt = []

    for i in range(k):
        try:
            final_cnt.append(tkn_cnt[i][0])
        except TypeError:
            final_cnt.append()
        except IndexError:
            pass
        
    return final_cnt


# Task 1.3
def find_min_count(tokens, min_count):
    '''
    Find the tokens that occur *at least* min_count times.

    Inputs:
        tokens: a list of tokens  (must be immutable)
        min_count: a non-negative integer

    Returns: set of tokens
    '''

    #Error checking (DO NOT MODIFY)
    if min_count < 0:
        raise ValueError("min_count must be a non-negative integer")

    dt = count_tokens(tokens)
    ts = set()

    for token, count in dt.items():
        if count >= min_count:
            ts.add(token)

    return ts


def term_frq(tokens):
    """
    Calculate the term frequency of each token in a list of tokens

    Inputs:
      list of tokens
    Returns: 
      dictionary of each token mapped to its frequency

    """

    dt = count_tokens(tokens)

    try: 
        most_frq_cnt = dt[find_top_k(tokens, 1)[0]]
    except IndexError:
        # for empty list, return empty dictionary
        most_frq_cnt = {}

    for token, count in dt.items():
        dt[token] = 0.5 + (0.5 * (count / most_frq_cnt))

    return dt


def numb_docs(D):
    """
    Calculate the number of documents a token is in within a list of documents
    
    Inputs:
      list of documents (list of lists)

    Returns:
      dictionary mapping each token to the number of documents it appears in
    """

    doc_tkns_lst = []
    doc_tkns_dict = {}

    for doc in D:
        doc_tkns_lst.extend(find_min_count(doc, 1))

    for token in doc_tkns_lst:
        doc_tkns_dict[token] = doc_tkns_dict.get(token, 0) + 1

    return doc_tkns_dict


def inv_doc_frq(D):
    """
    Calculate the idf of a list of documents

    Inputs:
      list of documents (list of lists)

    Returns:
      dictionary mapping each token to its idf score
    """
    
    nd = numb_docs(D)
    len_d = len(D)

    for token in nd:
        nd[token] = math.log(len_d / nd[token])

    return nd


def tf_idf(D):
    """
    Calculate tf-idf of a list of documents

    Inputs:
      list of documents (list of lists)

    Returns:
      list of dictionaries, with each dictionary mapping the tokens within it 
      to their corresponding tf-idf score
    """

    idf = inv_doc_frq(D)
    lst_dicts = []

    for doc in D:
        tf = term_frq(doc)
        for token in tf:
            tf[token] = tf[token] * idf[token]
        lst_dicts.append(tf)

    return lst_dicts


# Task 1.4
def find_salient(docs, threshold):
    '''
    Compute the salient words for each document.  A word is salient if
    its tf-idf score is strictly above a given threshold.

    Inputs:
      docs: list of list of tokens
      threshold: float

    Returns: list of sets of salient words
    '''

    tf_idf_lst = []

    for dictionary in tf_idf(docs):
        #iterate through list of dictionaries of tf-idf scores
        thresh_token = set()
        for token in dictionary:
            #iterate through each token in a particular dictionary
            if dictionary[token] > threshold:
                thresh_token.add(token)
        tf_idf_lst.append(thresh_token)

    return tf_idf_lst
