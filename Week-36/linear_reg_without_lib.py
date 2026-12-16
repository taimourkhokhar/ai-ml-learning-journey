# import numpy as np
# import matplotlib.pyplot as plt

# X=np.array([1,2,3,4,5],dtype= float)
# Y=np.array([3,5,6,9,11],dtype=float)

# b0=0.0
# b1=0.0
# learning_rate=0.01
# epochs=1000
# m=len(X)
# for epoch in range(epochs):
#     y_pred=b0+b1*X
#     error=Y-y_pred
#     db0=(-2/m)*np.sum(error)
#     db1=(-2/m)*np.sum(X*error)
#     b0=b0-learning_rate*db0
#     b1=b1-learning_rate*db1
# print("intercept",b0)
# print("slop",b1)

# hours=6
# prediction=b0+b1*hours
# print("prediction marks",prediction)


# plt.scatter(X,Y,label="Actual data")
# plt.plot(X,b0+b1*X,
#          color="Red",
#          label="Regression line")
# plt.xlabel("Hours studied")
# plt.ylabel("Marks")
# plt.legend()
# plt.show()



