score = 0

print("🎯 Welcome to the Python Quiz Game!")
print("-----------------------------------")

answer = input("1. What is the capital of Nepal? ")

if answer.lower() == "kathmandu":
    print("✅ Correct!")
    score += 1
else:
    print("❌ Wrong! The answer is Kathmandu.")

answer = input("2. What does CPU stand for? ")

if answer.lower() == "central processing unit":
    print("✅ Correct!")
    score += 1
else:
    print("❌ Wrong! The answer is Central Processing Unit.")

answer = input("3. Which keyword is used to create a function in Python? ")

if answer.lower() == "def":
    print("✅ Correct!")
    score += 1
else:
    print("❌ Wrong! The answer is def.")

answer = input("4. How many continents are there on Earth? ")

if answer == "7":
    print("✅ Correct!")
    score += 1
else:
    print("❌ Wrong! The answer is 7.")

answer = input("5. Who created Python? ")

if answer.lower() == "guido van rossum":
    print("✅ Correct!")
    score += 1
else:
    print("❌ Wrong! The answer is Guido van Rossum.")

print("\n🏆 Quiz Finished!")
print("Your score:", score, "/ 5")

if score == 5:
    print("🌟 Excellent!")
elif score >= 3:
    print("👍 Good Job!")
else:
    print("📚 Keep Learning!")