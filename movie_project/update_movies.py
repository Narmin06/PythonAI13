import pandas as pd
import requests
import time

API_KEY = "d9c7aa95"

df = pd.read_excel("real_movies_sample.xlsx")

for index, row in df.iterrows():
    title = row["Title"]
    print(f"{index + 1}. {title} axtarilir...")

    response = requests.get(
        "https://www.omdbapi.com/",
        params={
            "apikey": API_KEY,
            "t": title
        }
    )

    data = response.json()

    if data.get("Response") == "True":
        poster = data.get("Poster")

        if poster and poster != "N/A":
            df.at[index, "ImageUrl"] = poster
            print("Poster tapıldı")
        else:
            print("Poster yoxdur")
    else:
        print("Film tapılmadı")

    time.sleep(0.2)


df.to_excel(
    "real_movies_with_posters.xlsx",
    index=False
)

print("BÜTÜN FİLMLƏR HAZIRDIR")