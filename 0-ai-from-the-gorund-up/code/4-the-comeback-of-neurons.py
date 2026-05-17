"""
Backprobagation Learning Algorithm 
1. Forward Pass 
2. Compare error 
3. Backward Pass: propogate the error back and update weights 

"""
import math
import random 
# 1. Forward Pass 

input = [0, 1]
weights = [random.uniform(-1,1) for _ in range(9)]


def feed_forward (inputs, weights): 
    w11 = weights[0] 
    w12 = weights[1] 
    w21 = weights[2] 
    w22 = weights[3] 
    w31 = weights[4]
    w41 = weights[5]
    wbh1 = weights[6]
    wbh2 = weights[7]
    wbho = weights[8]

    first_hidden_neuron_sum = inputs[0] * w11 + inputs[1] * w21 + wbh1
    second_hidden_neuron_sum = inputs[0] * w12 + inputs[1] * w22 + wbh2

    sig1 = 1 / (1+math.exp(-1 * first_hidden_neuron_sum))
    sig2 = 1 / (1+math.exp(-1 * second_hidden_neuron_sum))

    output_neuron_sum = sig1*w31 + sig2*w41 + wbho 
    sig3 = 1 / (1+math.exp(-1 * output_neuron_sum))

    final_output = sig3
    return [sig1, sig2, final_output]


data = [[0,0], [1,0], [0,1], [1,1]]
res = [0, 1, 1, 0]

# training 
def train(inputs, weights, res, learning_rate=0.1): 
    epoch = 0 
    out = []
    while epoch < 100000: 
        for [i,j], result in zip(inputs, res):
            out = feed_forward([i,j], weights)

            # backprobogation starts now!
            predicted = out[2]
            err = result - predicted 
            delta_out = err * predicted * (1 - predicted)
            
            # compute delta for each hidden layer
            delta_h1 = delta_out * weights[4] * out[0] * (1 - out[0])
            delta_h2 = delta_out * weights[5] * out[1] * (1 - out[1])

            # update output layer weights
            weights[4] = weights[4] + learning_rate * delta_out * out[0] 
            weights[5] = weights[5] + learning_rate * delta_out * out[1] 

            # update hidden layer weights
            weights[0] = weights[0] + learning_rate * delta_h1 * i 
            weights[1] = weights[1] + learning_rate * delta_h2 * i 
            weights[2] = weights[2] + learning_rate * delta_h1 * j 
            weights[3] = weights[3] + learning_rate * delta_h2 * j 

            # update biases 
            weights[6] = weights[6] + learning_rate * delta_h1  
            weights[7] = weights[7] + learning_rate * delta_h2  
            weights[8] = weights[8] + learning_rate * delta_out  

        epoch += 1

train(data, weights, res)
print(f'weights: {weights}')
for [i,j] in data: 
    out = feed_forward([i,j], weights)
    print(out[2])
