import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

def recommend_products(user_vector, product_vectors):
    scores = cosine_similarity([user_vector], product_vectors)
    return scores[0]
