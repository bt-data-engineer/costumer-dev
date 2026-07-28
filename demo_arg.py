from sys import argv
print(argv[0])
print(argv[1])
print(argv[2])
print(argv[1:])
x =list(map(int, argv[1:]))
print("total all sum : ", sum(x))