# from matplotlib import pyplot as plt
import matplotlib.pyplot as plt

x = ["Dhaka","Chitta","Khulna","Rangpur","Rajshahi"]
y = [10,5,8,4,20]

plt.title("Weather Watch Data")
plt.xlabel("Average City")
plt.ylabel("Rainfall")

# plt.barh(x,y)
plt.bar(x,y)
plt.grid()
plt.show()


