def average(array):
    array = list(set(array))
    l = len(array)
    sm = sum(array)
    return sm / l
    
if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))
    result = average(arr)
    print(result)