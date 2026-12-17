#1й список описати 6 мов програмування
#2й список 2 мови які є у списку і 2 які нема
lang=["TypeScript", "JavaScript", "Python", "C#", "Java", "C++"]
print(lang)
lang2=["Python", "Java", "Ruby", "PHP"]
print(lang2)
langs=sorted(list(set(lang)&set(lang2)))
print("Спільні мови:",langs)
