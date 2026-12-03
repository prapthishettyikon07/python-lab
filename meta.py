def summarize (*scores ,**meta):
    avg = sum (scores)/len(scores)
    return {"average": avg, "details": meta}
print(summarize(80,90,100,subject = "maths", term = 1))