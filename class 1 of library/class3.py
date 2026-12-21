""" 
import requests
table_id='flightInfo'
URL='https://yetiairlines.com/flight-status'
response=requests.get(URL)
print(response)
response_text=response.text
print(response_text)  
"""

 #matplotlib
import matplotlib.pyplot as plt
x = range(-20, 20)
y = []

for x_val in x:
  y_value = x_val ** 2  # add any arbitary
  y.append(y_value)
""" plt.plot(x,y)
plt.title('Graph plotting')
plt.xlabel('x-axix')
plt.ylabel('Y-axis')
plt.show()
 """

fig, ax = plt.subplots()

ax.plot(x, y)
ax.set_title("Plot of y=x^2")
ax.set_xlabel("X Values")
ax.set_ylabel("Y Values")
ax.grid()
plt.show()
import seaborn as sns 
""" import seaborn as sns
sns.scatterplot(x="Height", y="Weight", data=df)
plt.show() """