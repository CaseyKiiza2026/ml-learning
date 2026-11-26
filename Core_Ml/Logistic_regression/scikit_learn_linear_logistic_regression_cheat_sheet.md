# Scikit-Learn Cheat Sheet: Linear & Logistic Regression

Use this file as a **translation guide** between the machine-learning concepts you understand and scikit-learn's library syntax.

---

## 1. Core scikit-learn pattern

Most scikit-learn models follow the same workflow:

```python
# 1. Import the model
from sklearn.some_module import SomeModel

# 2. Create a model object
model = SomeModel()

# 3. Train the model
model.fit(X, y)

# 4. Make predictions
predictions = model.predict(X_new)
```

### Concept translation

| Scikit-learn | Meaning |
|---|---|
| `model = SomeModel()` | Create an untrained model |
| `model.fit(X, y)` | Learn parameters from the training data |
| `model.predict(X_new)` | Use learned parameters to make predictions |
| `model.coef_` | Learned weights, \(w\) |
| `model.intercept_` | Learned bias, \(b\) |
| `X` | Feature matrix |
| `y` | Target values or labels |

---

# 2. Data-shape language

Scikit-learn expects:

```python
X.shape == (m, n)
y.shape == (m,)
```

Where:

- `m` = number of training examples
- `n` = number of features
- each row of `X` = one example
- each column of `X` = one feature
- each value in `y` = the correct target for one example

Example:

```python
X = [
    [2019, 50000, 1],
    [2021, 25000, 0],
    [2017, 90000, 2]
]

y = [28000, 35000, 19000]
```

Here:

- `m = 3`
- `n = 3`
- features might be `year`, `mileage`, and `accident_count`

## One feature still needs a 2D `X`

Incorrect:

```python
X = df["mileage"]
```

Correct:

```python
X = df[["mileage"]]
```

The double brackets preserve the required two-dimensional shape.

---

# 3. Linear regression

## Purpose

Use linear regression when the target is a **continuous number**.

Examples:

- vehicle price
- depreciation amount
- mileage
- fuel consumption

For the Vehicle Valuation Platform:

```text
vehicle features -> predicted current market value
```

## Import

```python
from sklearn.linear_model import LinearRegression
```

## Create the model

```python
model = LinearRegression()
```

At this point, the model has not learned anything.

## Train the model

```python
model.fit(X_train, y_train)
```

Conceptually, `fit()`:

1. receives the features and correct prices
2. finds coefficients that minimize squared prediction error
3. stores the learned coefficients inside `model`

Important: scikit-learn's `LinearRegression` solves ordinary least squares internally. It does not necessarily run the manual gradient-descent loop you coded.

## Make predictions

```python
y_pred = model.predict(X_test)
```

For one new car:

```python
new_car = [[2019, 50000, 1]]
predicted_price = model.predict(new_car)
```

The result is an array:

```python
print(predicted_price[0])
```

## Inspect learned parameters

```python
weights = model.coef_
bias = model.intercept_
```

Translation:

```text
model.coef_      = w
model.intercept_ = b
```

For multiple features:

```python
for feature, weight in zip(feature_names, model.coef_):
    print(feature, weight)
```

## Linear-regression model equation

```text
prediction = w1*x1 + w2*x2 + ... + wn*xn + b
```

Scikit-learn performs that calculation when you call:

```python
model.predict(X_new)
```

---

# 4. Logistic regression

## Purpose

Use logistic regression when the target is a **class label**.

Examples:

- fraudulent / not fraudulent
- likely to sell / unlikely to sell
- severe accident / no severe accident
- high-depreciation risk / low-depreciation risk

Logistic regression is a classifier despite the word **regression** in its name.

## Import

```python
from sklearn.linear_model import LogisticRegression
```

## Create the model

```python
model = LogisticRegression()
```

A practical version that allows more training iterations:

```python
model = LogisticRegression(max_iter=1000)
```

## Train the model

```python
model.fit(X_train, y_train)
```

Conceptually, `fit()`:

1. uses the features to calculate class probabilities
2. measures error using logistic loss
3. adjusts parameters using an optimization solver
4. stores the learned parameters

Scikit-learn's `LogisticRegression` applies regularization by default.

## Predict class labels

```python
y_pred = model.predict(X_test)
```

Possible result:

```python
[0, 1, 1, 0]
```

This returns final class decisions.

## Predict probabilities

```python
probabilities = model.predict_proba(X_test)
```

Example output:

```python
[
    [0.80, 0.20],
    [0.15, 0.85]
]
```

Interpretation:

```text
row 1: 80% probability of class 0, 20% probability of class 1
row 2: 15% probability of class 0, 85% probability of class 1
```

To get only the probability of class `1`:

```python
class_1_probability = model.predict_proba(X_test)[:, 1]
```

## Inspect learned parameters

```python
weights = model.coef_
bias = model.intercept_
```

For binary logistic regression:

```python
model.coef_.shape
# (1, n_features)

model.intercept_.shape
# (1,)
```

To access the one-dimensional weight vector:

```python
weights = model.coef_[0]
bias = model.intercept_[0]
```

## Classes and their order

```python
model.classes_
```

This tells you the order used by `predict_proba()`.

Example:

```python
model.classes_
# array([0, 1])
```

Then:

```text
predict_proba() column 0 -> probability of class 0
predict_proba() column 1 -> probability of class 1
```

Never assume the probability-column order without checking `model.classes_`.

---

# 5. `fit`, `predict`, and `predict_proba`

## `fit(X, y)`

```python
model.fit(X_train, y_train)
```

Meaning:

> Learn the relationship between features and targets.

Manual-algorithm equivalent:

```text
initialize parameters
calculate predictions
calculate gradients
update parameters
repeat
```

## `predict(X)`

```python
model.predict(X_test)
```

Meaning:

> Use the learned model to produce final outputs.

For linear regression:

```text
returns predicted numbers
```

For logistic regression:

```text
returns predicted classes
```

## `predict_proba(X)`

```python
model.predict_proba(X_test)
```

Meaning:

> Return the estimated probability of each class.

Only classifiers that support probability estimates provide this method.

---

# 6. Splitting training and testing data

```python
from sklearn.model_selection import train_test_split
```

```python
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
```

## Meaning

| Argument | Meaning |
|---|---|
| `test_size=0.2` | Put 20% of the data into the test set |
| `random_state=42` | Make the split reproducible |
| `X_train` | Features used to train |
| `y_train` | Correct targets used to train |
| `X_test` | Features held back for testing |
| `y_test` | Correct answers held back for testing |

For classification, you may later use:

```python
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)
```

`stratify=y` tries to preserve the class proportions in both splits.

---

# 7. Feature scaling

```python
from sklearn.preprocessing import StandardScaler
```

## Correct sequence

```python
scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
```

## Meaning

```python
scaler.fit(X_train)
```

Learns the training-set mean and standard deviation.

```python
scaler.transform(X_train)
```

Uses those learned values to scale the training data.

```python
scaler.fit_transform(X_train)
```

Performs `fit()` and `transform()` in one step.

```python
scaler.transform(X_test)
```

Scales test data using the **training-set statistics**.

## Critical rule

Do not do this:

```python
X_test_scaled = scaler.fit_transform(X_test)
```

That would let the test set calculate its own scaling statistics and create inconsistent processing.

## Scaling one new vehicle

```python
new_car_scaled = scaler.transform(new_car)
prediction = model.predict(new_car_scaled)
```

Use the same scaler that was fitted on the training data.

---

# 8. Linear-regression evaluation language

These metrics belong to a later evaluation phase, but know the names.

## Mean Absolute Error

```python
from sklearn.metrics import mean_absolute_error

mae = mean_absolute_error(y_test, y_pred)
```

Meaning:

> Average absolute prediction error, in the target's original units.

For vehicle prices:

```text
MAE = 2500
```

means predictions are off by about `$2,500` on average.

## Mean Squared Error

```python
from sklearn.metrics import mean_squared_error

mse = mean_squared_error(y_test, y_pred)
```

Meaning:

> Average squared prediction error.

Large errors are penalized more heavily.

## Root Mean Squared Error

```python
from sklearn.metrics import root_mean_squared_error

rmse = root_mean_squared_error(y_test, y_pred)
```

Meaning:

> Square root of MSE, returned in the target's original units.

## R-squared

```python
from sklearn.metrics import r2_score

r2 = r2_score(y_test, y_pred)
```

Meaning:

> How much of the target variation is explained by the model relative to predicting the mean.

Do not interpret R-squared as prediction accuracy.

---

# 9. Logistic-regression evaluation language

## Accuracy

```python
from sklearn.metrics import accuracy_score

accuracy = accuracy_score(y_test, y_pred)
```

Meaning:

> Fraction of labels predicted correctly.

Example:

```text
accuracy = 0.87
```

means 87% of predictions matched the labels.

Accuracy can be misleading when classes are imbalanced.

Other classification metrics—precision, recall, F1, confusion matrix—should be added when you study model evaluation.

---

# 10. Complete linear-regression template

```python
import numpy as np
import pandas as pd

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    root_mean_squared_error,
    r2_score,
)

# ---------------------------------
# 1. Select features and target
# ---------------------------------

feature_names = [
    "year",
    "mileage",
    "owner_count",
]

X = df[feature_names]
y = df["price"]

# ---------------------------------
# 2. Split the data
# ---------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
)

# ---------------------------------
# 3. Create and train the model
# ---------------------------------

model = LinearRegression()
model.fit(X_train, y_train)

# ---------------------------------
# 4. Predict
# ---------------------------------

y_pred = model.predict(X_test)

# ---------------------------------
# 5. Inspect parameters
# ---------------------------------

print("Weights:", model.coef_)
print("Bias:", model.intercept_)

# ---------------------------------
# 6. Evaluate
# ---------------------------------

mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = root_mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)
print("R²:", r2)
```

---

# 11. Complete logistic-regression template

```python
import numpy as np
import pandas as pd

from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

# ---------------------------------
# 1. Select features and label
# ---------------------------------

feature_names = [
    "mileage",
    "vehicle_age",
    "owner_count",
]

X = df[feature_names]
y = df["high_depreciation_risk"]

# ---------------------------------
# 2. Split the data
# ---------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y,
)

# ---------------------------------
# 3. Scale the features
# ---------------------------------

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# ---------------------------------
# 4. Create and train the model
# ---------------------------------

model = LogisticRegression(max_iter=1000)
model.fit(X_train_scaled, y_train)

# ---------------------------------
# 5. Predict classes
# ---------------------------------

y_pred = model.predict(X_test_scaled)

# ---------------------------------
# 6. Predict probabilities
# ---------------------------------

y_probability = model.predict_proba(X_test_scaled)[:, 1]

# ---------------------------------
# 7. Inspect parameters
# ---------------------------------

print("Weights:", model.coef_[0])
print("Bias:", model.intercept_[0])
print("Class order:", model.classes_)

# ---------------------------------
# 8. Evaluate
# ---------------------------------

accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)
```

---

# 12. Common errors and what they mean

## Error: expected 2D array

Cause:

```python
X = df["mileage"]
```

Fix:

```python
X = df[["mileage"]]
```

Or for one manual example:

```python
new_car = [[50000]]
```

---

## Error: inconsistent numbers of samples

Cause:

```text
X and y contain different numbers of rows
```

Check:

```python
print(X.shape)
print(y.shape)
```

Their first dimensions must match.

---

## Error: model is not fitted

Cause:

```python
model.predict(X_test)
```

was called before:

```python
model.fit(X_train, y_train)
```

---

## Convergence warning in logistic regression

Possible initial response:

```python
model = LogisticRegression(max_iter=1000)
```

Feature scaling may also help:

```python
scaler = StandardScaler()
```

Do not blindly increase `max_iter` without checking feature scales and data quality.

---

## Error caused by strings

Most estimators cannot directly use raw strings such as:

```text
"Audi"
"automatic"
"gasoline"
```

Categorical features need numerical encoding before model training. Do not invent arbitrary numeric rankings such as:

```text
Audi = 1
BMW = 2
Toyota = 3
```

unless the numbers genuinely represent an ordered quantity.

---

# 13. Library syntax versus core ML knowledge

## Core ML concepts — understand deeply

- feature matrix \(X\)
- target \(y\)
- weights \(w\)
- bias \(b\)
- prediction
- residual or error
- loss and cost
- gradient
- learning rate
- overfitting
- train/test separation
- feature scaling
- evaluation metrics

## Helper-library syntax — know how to use, not memorize blindly

- import paths
- `LinearRegression()`
- `LogisticRegression()`
- `.fit()`
- `.predict()`
- `.predict_proba()`
- `.coef_`
- `.intercept_`
- `.classes_`
- `train_test_split()`
- `StandardScaler()`
- metric function names

---

# 14. Manual code to scikit-learn translation

| Your manual implementation | Scikit-learn equivalent |
|---|---|
| initialize `w` and `b` | create the model object |
| prediction function | `model.predict()` |
| sigmoid | handled internally by `LogisticRegression` |
| cost function | handled internally during `fit()` |
| gradient function | handled internally during `fit()` |
| gradient-descent loop | optimization performed during `fit()` |
| final `w` | `model.coef_` |
| final `b` | `model.intercept_` |
| probability output | `model.predict_proba()` |
| class threshold | handled by `model.predict()` |

Important distinction:

```text
LinearRegression.fit()
```

usually solves ordinary least squares directly rather than using your manual gradient-descent implementation.

---

# 15. Vehicle Valuation Platform connection

## Current baseline task

Your current project is a regression problem:

```text
vehicle characteristics -> current market price
```

Start with:

```python
model = LinearRegression()
model.fit(X_train, y_train)
```

Candidate numerical features may include:

```text
vehicle age
mileage
owner count
engine displacement
days listed
```

Only use features that are valid, understood, cleaned, and represented in the training data.

## Possible later classification task

Logistic regression could later support a separate feature such as:

```text
Will this vehicle have high depreciation risk?
```

Possible labels:

```text
1 = high depreciation risk
0 = not high depreciation risk
```

That is separate from predicting the exact price.

---

# 16. Five-line memory anchor

```python
model = LinearRegression()      # create
model.fit(X_train, y_train)     # learn
y_pred = model.predict(X_test)  # predict
w = model.coef_                 # weights
b = model.intercept_            # bias
```

For logistic regression:

```python
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
probability = model.predict_proba(X_test)[:, 1]
```

---

# 17. Questions to ask whenever you see scikit-learn code

1. What are the features in `X`?
2. What does `y` represent?
3. Is this regression or classification?
4. What exactly does `fit()` learn here?
5. What does `predict()` return?
6. What shape should the input have?
7. Were preprocessing steps learned only from training data?
8. Which metric matches the business problem?
9. Does the prediction stay within the scope represented by the training data?
10. Can I explain the result in terms of weights, bias, and features?
