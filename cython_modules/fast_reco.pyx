cpdef float fast_score(double[:] u, double[:] p):
    cdef int i
    cdef float score = 0
    for i in range(len(u)):
        score += u[i] * p[i]
    return score
