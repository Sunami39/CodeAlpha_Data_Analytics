
import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://books.toscrape.com/"

response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")

    books = []

    for book in soup.find_all("article", class_="product_pod"):
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        rating = book.p["class"][1]

        books.append({
            "Title": title,
            "Price": price,
            "Rating": rating
        })

    df = pd.DataFrame(books)

    df.to_csv("books_dataset.csv", index=False)

    print("Web scraping successful!")
    print("Total books collected:", len(df))
    print(df.head())

else:
    print("Website could not be accessed.")
    print("Status code:", response.status_code)


# DATA ANALYSIS

# Convert price into numeric values
df["Price"] = (
    df["Price"]
    .astype(str)
    .str.replace("£", "", regex=False)
    .str.strip()
)

df["Price"] = df["Price"].astype(str).str.replace(r"[^\d.-]", "", regex=True)
df["Price"] = pd.to_numeric(df["Price"])

print("\n----- BOOK DATA ANALYSIS -----")

# Total books
print("Total Books:", len(df))

# Average price
print("Average Price: £", round(df["Price"].mean(), 2))

# Highest price
print("Highest Price: £", df["Price"].max())

# Lowest price
print("Lowest Price: £", df["Price"].min())

# Rating analysis
print("\nRating-wise Book Count:")
print(df["Rating"].value_counts())

# Save cleaned dataset
df.to_csv("books_dataset.csv", index=False)

print("\nAnalysis completed successfully!")
