def validate_tweet(name):
    with open(name, "r") as tweet:
        tweet_content = tweet.read()
    
    if len(tweet_content) > 1 and len(tweet_content) < 280:
        if tweet_content[0] != " " and tweet_content[-1] != " ":
            return "Valid Tweet"
        
    return "Invalid Tweet"

print(validate_tweet("empty_tweet.txt"))    # False
print(validate_tweet("invalid_tweet.txt"))  # False
print(validate_tweet("valid_tweet.txt"))    # True