"""
3 neurons: a, b, c
a,b = [inp1, inp2]
aw,bw = [w1, w2]
c = a*aw + bw * b

AND 
i1   i2  AND  w1  w2  threshold
0    0   0    1   1   2
1    0   0     
1    1   1
0    1   0     


OR
i1  i2  OR  w1  w2   threshold
0   0   0   1   1    1
0   1   1
1   0   1
1   1   1

NOT 
i1  Not  w1  threshold
0   1    -1   0     
1   0    -1   0

I1` * w + I1 * w = w
"""

def neuron_firing (inputs, weights, threshold):
    weighted_sum = 0
    for i, j in zip(inputs, weights):
        weighted_sum += (i*j) 
    if weighted_sum >= threshold: 
        return True 
    return False 

print('=============================')
print('Test the AND Funciton') 
print('=============================')
print('inputs [1,1]: fires') if neuron_firing([1,1], [1,1], 2) else print('inputs [1,1]: does NOT fire')
print('inputs [1,0]: fires') if neuron_firing([1,0], [1,1], 2) else print('inputs [1,0]: does NOT fire')
print('inputs [0,1]: fires') if neuron_firing([0,1], [1,1], 2) else print('inputs [0,1]: does NOT fire')
print('inputs [0,0]: fires') if neuron_firing([0,0], [1,1], 2) else print('inputs [0,0]: does NOT fire')
print('\n')



print('=============================')
print('Test the OR Funciton') 
print('=============================')
print('inputs [1,1]: fires') if neuron_firing([1,1], [1,1], 1) else print('inputs [1,1]: does NOT fire')
print('inputs [1,0]: fires') if neuron_firing([1,0], [1,1], 1) else print('inputs [1,0]: does NOT fire')
print('inputs [0,1]: fires') if neuron_firing([0,1], [1,1], 1) else print('inputs [0,1]: does NOT fire')
print('inputs [0,0]: fires') if neuron_firing([0,0], [1,1], 1) else print('inputs [0,0]: does NOT fire')
print('\n')

print('=============================')
print('Test the NOT Funciton') 
print('=============================')
print('inputs [1]: fires') if neuron_firing([1], [-1], 0) else print('input [1]: does NOT fire')
print('inputs [0]: fires') if neuron_firing([0], [-1], 0) else print('input [0]: does NOT fire')
print('=============================')