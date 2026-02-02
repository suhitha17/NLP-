def levenshtein_distance(word1, word2):
    m = len(word1)
    n = len(word2)
    dp = [[0 for _ in range(n + 1)] for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
                cost = 0
            else:
                cost = 1
            dp[i][j] = min(
                dp[i - 1][j] + 1,     
                dp[i][j - 1] + 1,     
                dp[i - 1][j - 1] + cost 
            )
    return dp[m][n]
word1 = "start"
word2 = "stare"
distance = levenshtein_distance(word1, word2)
print("Word 1:", word1)
print("Word 2:", word2)
print("Levenshtein Edit Distance:", distance)
