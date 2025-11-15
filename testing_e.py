from enforcement import decide, write_decision

repo_url = "https://github.com/octocat/Hello-World"
score = 85
threshold = 70

decision = decide(score, threshold)
print("Decision:", decision)

write_decision(repo_url, score, threshold, decision)

print("Decision file created: decision.json")
