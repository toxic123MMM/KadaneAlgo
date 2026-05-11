# Progrm to find max subarray sum
def maxSubarraysum(a,a_size):
    max = -9999999999
    cmax = 0
    #add surrent element  to surrent max , sheck if cmax > max if yes update max, if cmax is less than 0 then reset it to 0
    for i in range(0,a_size):
        cmax = cmax + a[i]
        if (max < cmax):
            max = cmax
        if cmax < 0:
            cmax = 0
    return max
a = [1,-2,3,-4,5,-6,7,-8,9,22,-25]
print(maxSubarraysum(a,len(a)))
