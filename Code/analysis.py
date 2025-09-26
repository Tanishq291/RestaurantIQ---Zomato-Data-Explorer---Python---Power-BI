#IMPORTING REQUIRED LIBRARIES
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import re

#=======================================================================================================================

#LOADING DATASET
df = pd.read_csv(r"E:/Projects/Zomato/Dataset/Zomato .csv")
pd.set_option("display.max_columns", None)

#=======================================================================================================================

#BASIC STATISTICS
#Size of dataset
print(df.shape)

#Datatypes of dataset
print(df.info())

#Checking null/missing values
print(df.isnull().sum())

#=======================================================================================================================

#CLEANING RESTAURANT NAME
#Fixing encoding and decoding issues
df["restaurant name"] = df["restaurant name"].astype(str).str.encode("latin1").str.decode("utf-8")

#Using regex method for cleaning
def clean_restaurant_name(name):
    return re.sub(r"[^a-zA-Z0-9\s]", "", name)

df["restaurant name"] = df["restaurant name"].apply(clean_restaurant_name)


#HANDILING NULL VALUES (RATING AND AVG COST)
x = df["Rating"].mode()[0]
df["Rating"] = df["Rating"].fillna(x)

y = df["Avg cost for two"].mode()[0]
df["Avg cost for two"] = df["Avg cost for two"].fillna(y)

#=======================================================================================================================

#BASIC STATISTICS OF NUMERIC DATA
print(df.describe())

#=======================================================================================================================


#VISUALIZATION (INSIGHTS)
#Restaurant type count
order = df["restaurant type"].value_counts(ascending=True).index
ax = sns.countplot(data=df, x="restaurant type", order=order, color="green")

for container in ax.containers:
    ax.bar_label(container, fmt="%d", label_type="edge")
plt.title("Restaurant Type Count")
plt.xticks(rotation=90)
plt.show()

#=======================================================================================================================

#Cuisine Type
cus = df["Main cuisine type"].value_counts(ascending=False).index
sns.countplot(data=df, x="Main cuisine type", order=cus, color="green")
plt.title("Cuisine Type")
plt.xticks(rotation=90)
plt.show()

#=======================================================================================================================

#Percentage of Online Orders
online_order = df["online orders"].value_counts()
labels = online_order.index
size = online_order.values
 
plt.pie(size, labels=labels, autopct="%1.1f%%",
        startangle=120, colors=["#5EDC1F", "#487800"])
plt.title("Percentage of Online Orders")
plt.show()

#=======================================================================================================================

#Rating by Restaurant Type
sns.lineplot(data=df, x="restaurant type", y="Rating",
             errorbar=None, marker="o", color="green")
plt.grid(True)
plt.xticks(rotation=90)
plt.title("Rating by Restaurant Type")
plt.show()

#=======================================================================================================================

#Rating by Areas
sns.lineplot(data=df, x="area", y="Rating",
             errorbar=None, marker="o", color="green")
plt.grid(True)
plt.xticks(rotation=90)
plt.title("Rating by Areas")
plt.show()

#=======================================================================================================================

#Count of Avg cost
avg = df["Avg cost for two"].value_counts(ascending=True).index
sns.countplot(data=df, x="Avg cost for two", order=avg, color="green")
plt.title("Count of Avg cost")
plt.xticks(rotation=90)
plt.show()

#=======================================================================================================================
