a = int(input())


if (a % 4 == 0 and a % 100 != 0) or (a % 400 == 0):
    print(f'12/09/{a:04d}')
else:
    print(f'13/09/{a:04d}')