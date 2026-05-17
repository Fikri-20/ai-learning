
"""
given training data of XOR Operation 
the neural net should figure out the parameters (weights, and threshold)
BY ITSELF. 
"""

# Training Data 
input = [[0,0], [0,1], [1,0], [1,1]] 
res  = [0, 1, 1, 0]

# Initial weights and threshold (zeroed)

def predict (input, res):
    w = [0,0]
    threshold = 0
    epochs = 0 
    done = 0
    while epochs < 100: 
        no_error = 0 
        for [i,j], result in zip(input, res):
            # print(f'turn: {turn}')
            predict_res = 0
            weighted_sum = i*w[0] + j*w[1]
            if(weighted_sum >= threshold): predict_res = 1
            w[0] = w[0] + (result - predict_res) * i 
            w[1] = w[1] + (result - predict_res) * j 
            threshold = threshold - (result - predict_res) 
            if(result != predict_res): no_error += 1
            # turn += 1
            # if(w[0] == 1 && w[1] == 1 && threshold == 2): 
            #   break 
        epochs += 1 
        if(not no_error): 
            print('=============================================')
            print(f'FINAL: weights after training: {w} \nthreshold after training: {threshold}')
            done = 1 
        else: 
            print(f'INPROCESS (epoch:{epochs}): weights after training: {w} \nthreshold after training: {threshold}')

predict(input, res)



