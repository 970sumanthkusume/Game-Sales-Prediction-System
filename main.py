import pandas as pd
import numpy as np

df = pd.read_csv(r"C:\Users\temp\Desktop\desktop\gee\geekl\sales_data_test.csv")
df1 = pd.read_csv(r"C:\Users\temp\Desktop\desktop\gee\geekl\sales_data_training.csv")

ytest = df["total_earnings"]
xtest = df.drop(["total_earnings"], axis=1)
ytrain = df1["total_earnings"]
xtrain = df1.drop(["total_earnings"], axis=1)

from sklearn.tree import DecisionTreeRegressor
regressor = DecisionTreeRegressor(max_depth=9, max_leaf_nodes=90, min_samples_leaf=2, splitter='best')
regressor.fit(xtrain, ytrain)

tuned_pred = regressor.predict(xtest)

print(regressor.score(xtrain, ytrain))

import numpy as np

arr = np.array([[3.0, 0, 1, 1, 1, 0, 0, 1, 29.99]])
sample = pd.DataFrame(arr, columns=['critic_rating', 'is_action', 'is_exclusive_to_us', 'is_portable', 'is_role_playing', 'is_sequel', 'is_sports', 'suitable_for_kids', 'unit_price'])

samout = regressor.predict(sample)

samout_list = samout.tolist()
print(samout_list[0])

# Save the trained model (regressor) to the existing 'salespredict.pkl' file
import pickle
with open(r'C:\Users\temp\Desktop\desktop\gee\geekl\salespredict.pkl', 'wb') as file:
    pickle.dump(regressor, file)
