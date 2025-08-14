import numpy as np
import matplotlib.pyplot as plt

#Sample sale of different restaurents through Zomato

sales_all = np.array([[1, 220000, 285000, 360000],  #pizza hub      (2022,2023,2024)
                      [2, 340000, 130000, 20000],  #dominos        (2022,2023,2024)
                      [3, 15000, 285000, 376000],  #McD            (2022,2023,2024)
                      [4, 148000, 279000, 25000]   #Burger King    (2022,2023,2024)
                    ])
print("Sale of Dominos:\n",sales_all[1,1:])
#print("Total sale of Dominos:\n",np.sum(sales_all[1,1:]))
#print("Total sale of Zomato in 2023:\n",np.sum(sales_all[:,2]))
print("Total sale of zomato year wise: ",np.sum(sales_all[:,1:],axis=0))
#print("Total sale of each restaurent year wise:\n",np.sum(sales_all[:,1:],axis=1))
print("Max sale Zomato in 22022:",np.max(sales_all[:,1]))
#print("Average sale of McD over the years:",np.average(sales_all[2,1:]))
print("Cumulative sale of Burger King over the years:",np.cumsum(sales_all[3,1:]))

avg_sale = np.average(sales_all[:,1:],axis=0)
print(avg_sale)
plt.figure(figsize=(4,4))
plt.plot(avg_sale)
plt.title("Average Sale of Zomato Per Year")
plt.xlabel("Years")
plt.ylabel("Sales")
plt.grid(True)
plt.show()