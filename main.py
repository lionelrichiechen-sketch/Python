import time
import random
results = []
print("----Reaction Test!---")
time.sleep(0.5)
print("Press any key when playing")
for round in range(1,6):
    input("Press ENTER when you're ready...")

    wait_time = random.uniform(1,5)

    time.sleep(wait_time)
    print("GO!")
    start = time.perf_counter()
    input()
    end = time.perf_counter()
    reactionTime = (end - start)*1000
    results.append(reactionTime)

for i, result in enumerate(results, start=1):
    if result < 100:
        print("False start! Too fast to be realistic.")
    else:
        print(f"Reaction time: {result:.2f} ms")
        
best_reaction_time = min(results)
avrg_reaction_time = sum(results) / len(results)
      
if avrg_reaction_time < 200:
    rank = "Elite"
elif avrg_reaction_time < 250:
    rank = "Pro"
elif avrg_reaction_time < 300:
    rank = "Intermediate"
else:
    rank = "Beginner"
print(f"Best reaction time: {best_reaction_time:.2f} ms")
print(f"Average reaction time: {avrg_reaction_time:.2f} ms")
print(f"Your rank: {rank}")


#New project
