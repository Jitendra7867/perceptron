from sklearn.linear_model import Perceptron
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split

x, y = make_classification(n_samples=100, n_features=20, n_classes=2, random_state=42)
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

clfr = Perceptron(
    max_iter=1000,
    tol=1e-3,   
    random_state=42,
    shuffle=True,
    eta0=0.01
)
clfr.fit(x_train, y_train)
accuracy = clfr.score(x_test, y_test)
print(f"Accuracy: {accuracy}")