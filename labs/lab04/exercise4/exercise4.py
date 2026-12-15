# Lab 04 Exercise 4: Class Rep Election
def count_votes(votes, num_candidates):
    candidate_votes = []
    for i in range(1, num_candidates+1):
        count = 0
        for item in votes:
            if item == i:
                count += 1
        candidate_votes.append(count)
    return candidate_votes

def has_majority(votes, num_candidates):
    candidate_votes = count_votes(votes, num_candidates)
    half_of_votes = sum(candidate_votes)/2
    for item in candidate_votes:
        if item > half_of_votes:
            return True
    return False