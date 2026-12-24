questions = [
    {
        "question": "What is the capital of India?",
        "options": ["Mumbai", "New Delhi", "Kolkata", "Chennai"],
        "answer": 2
    },
    {
        "question": "Which language is used for Arduino programming?",
        "options": ["Python", "Java", "C/C++", "HTML"],
        "answer": 3
    },
    {
        "question": "What does IoT stand for?",
        "options": ["Internet of Things", "Input of Technology", "Internet of Tools", "Internal of Things"],
        "answer": 1
    },
    {
        "question": "Which sensor is used to measure temperature and humidity?",
        "options": ["LDR", "DHT11", "IR Sensor", "Ultrasonic Sensor"],
        "answer": 2
    },
    {
        "question": "What is 15 + 25?",
        "options": ["30", "35", "40", "45"],
        "answer": 3
    }
]

score = 0

print("Welcome to Quiz App")
print("-------------------")

for i, q in enumerate(questions, start=1):
    print(f"\nQuestion {i}: {q['question']}")
    for j, option in enumerate(q["options"], start=1):
        print(f"{j}. {option}")
    
    user_answer = int(input("Enter your answer (1-4): "))
    
    if user_answer == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")

print("\n-------------------")
print(f"Your Final Score: {score}/{len(questions)}")
