"""
Voting System

Task:
- Implement a simple voting system.
- Store candidates in a dictionary { "candidate_name": vote_count }
- Allow voters (by ID) to vote only once.
- Use *args to register multiple candidates at once.
- Use **kwargs to update candidate details like party, region.


// NOT FOR THIS ASSIGNMENT
Future OOP Extension:
- Candidate as a class.
- Voter as a class with has_voted flag.
- Election as a manager class.
"""

candidates = {}
voters = set()

def register_candidates(*args, **kwargs):
    """Register candidates with optional metadata.
    """
    for name in args:
        if name not in candidates:
            candidates[name] = {"votes": 0}
            candidates[name].update(kwargs)
    pass

def cast_vote(voter_id, candidate):
    """Cast vote if voter has not voted before.
        after all the vote logic is completeted sucessfully,
        return: Vote casted for {candidate}.
    """
    if voter_id in voters:
        return f"Voter {voter_id} has already voted."
    
    if candidate not in candidates:
        return f"Candidate {candidate} not found."
    
    candidates[candidate]["votes"] += 1
    voters.add(voter_id)
    return f"Vote casted for {candidate}."
    pass

def election_result():
    """Return the winner(s)."""
    if not candidates:
        return {"winners": [], "candidates": candidates}
    
    # Find max vote count
    max_votes = max(c["votes"] for c in candidates.values())
    
    # Find all candidates with max votes (in case of tie)
    winners = [name for name, c in candidates.items() if c["votes"] == max_votes]
    
    return {"winners": winners, "candidates": candidates}
    # max_votes = #add logic
    # winners = #add logic
    # return {"winners": winners, "candidates": candidates}

register_candidates("Alice", "Bob", party="Independent", region="North")
register_candidates("Charlie", party="Green", region="South")

print(cast_vote("V001", "Alice"))
print(cast_vote("V002", "Bob"))
print(cast_vote("V001", "Charlie"))  # should be rejected (already voted)
print(cast_vote("V003", "Alice"))

print(election_result())
