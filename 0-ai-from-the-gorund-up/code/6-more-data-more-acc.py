
"""
More data -> More accuracy (althogh same algorithm used!)
In the real world, the Banko and Brill finding was about complex NLP tasks
where even simple algorithms improved dramatically with massive data. The
insight still holds — you just saw it with the first jump.
"""


from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score 

# generate a large pool of data 
X, y = make_classification(n_samples=120000, n_features=20, random_state=42, flip_y=0.1, class_sep=0.5)

# hold out a fixed test set
X_train_full, X_test, y_train_full, y_test = train_test_split (X, y, test_size=.1667, random_state=42)

sample_sizes = [100, 1000, 10000, 100000]

for size in sample_sizes:
    # take only `size` samples from the training pool
    X_train = X_train_full[:size]
    y_train = y_train_full[:size]

    # train
    model = LogisticRegression()
    model.fit(X_train, y_train)

    # evaluate on the fixed test set
    predictions = model.predict(X_test)
    acc = accuracy_score(y_test, predictions)

    print(f'samples: {size} | accuracy: {acc:.4f}')

