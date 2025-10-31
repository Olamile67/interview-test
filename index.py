from collections import Counter
import statistics
import random
# storing the color data
data = {
    "Monday": ["green", "yellow", "green", "brown", "blue", "pink", "blue", "yellow", "orange", "cream", "orange", "red", "white", "blue", "white", "blue", "blue", "green"],
    "Tuesday": ["ash", "brown", "green", "brown", "blue", "blue", "pink", "pink", "orange", "orange", "red", "white", "blue", "white", "white", "blue", "blue", "blue"],
    "Wednesday": ["green", "yellow", "green", "brown", "blue", "pink", "red", "yellow", "orange", "red", "orange", "red", "blue", "blue", "white", "blue", "white"],
    "Thursday": ["blue", "green", "white", "blue", "brown", "pink", "yellow", "orange", "cream", "orange", "red", "white", "blue", "blue", "white", "blue", "white", "blue"],
    "Friday": ["green", "white", "green", "brown", "blue", "blue", "black", "white", "orange", "red", "red", "red", "white", "blue", "white", "blue", "blue", "white"]
}

#counting the colors 
all_colors = []
for day_colors in data.values():
    all_colors.extend(day_colors)

color_counts = Counter(all_colors)
print("Color Frequencies:\n", color_counts)

#Mean: Total color mentions / Number of different colors
mean = sum(color_counts.values()) / len(color_counts)
print(f"Mean frequency: {mean:.2f}")

#Mode (most frequent color)
most_common = color_counts.most_common(1)[0]
print(f"\nMost common color: {most_common[0]} ({most_common[1]} times)")

#Median
sorted_counts = sorted(color_counts.values())
median = statistics.median(sorted_counts)
print(f"Median frequency: {median}")

#Variance
variance = statistics.variance(color_counts.values())
print(f"variance: {variance:.2f}")



#Random 4 digit binary to base 10
binary = ''.join(random.choice(['0', '1']) for _ in range(4))
base10 = int(binary, 2)
print(f"\nRandom binary : {binary} > base10: {base10}")

#Fibonacci sequence
def fibonacci(n):
    sequence = [0, 1]
    while len(sequence) < n:
        sequence.append(sequence[-1] + sequence[-2])
    return sequence

print("\nFirst 50 Fibonacci numbers:")
print(fibonacci(50))


