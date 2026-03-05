import math

def T(n):
    if n == 1:
        return 1
    return 4 * T(n//2) + n*n

inputs = [2,4,8,16,32,64]
results = []

for n in inputs:
    value = T(n)
    predicted = n*n*math.log2(n)
    results.append((n, value, predicted))

print(" n        T(n)        n^2 log n")
print("-----------------------------------")

for r in results:
    print(f"{r[0]:<5} {r[1]:<12} {int(r[2])}")

with open("substitution_results.txt", "w") as f:
    f.write("Recurrence: T(n) = 4T(n/2) + n^2\n\n")
    f.write("n\tT(n)\t\t n^2 log n\n")
    
    for r in results:
        f.write(f"{r[0]}\t{r[1]}\t\t{int(r[2])}\n")

    f.write("\nObserved growth matches approximately O(n^2 log n)\n")

print("Program executed")