#take marks as input from uder
print("Enter marks obtained in 4 subjects: ")
math = int(input("maths :"))
english = int(input("english :"))
science = int(input("science :"))
mandarin = int(input("mandarin :"))

#Let's calculate the percentage of marks
sum = math+english+science+mandarin
print("sum of math,english,science and mandarin" ,sum)

perc = (sum/400)*100

print(end= "Percentage mark =")
print(perc)