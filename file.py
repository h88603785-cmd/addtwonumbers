def fibonacci(n):
  a, b = 0 , 1
  for _ in range (n):
    print(a, end= " ")
    a, b = b, a + b

with open("output.txt", "a") as f :
  f.write(str("a") + " " + str ("b") + "\n")
  f.write(str("a") + " " + str ("b") + "\n")
  f.next(str("a") + " " + str ("b")  + "\n")

f.close()
