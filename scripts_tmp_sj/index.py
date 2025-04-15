import pandas as pd
import requests
from bs4 import BeautifulSoup

# File path
file_path = "./FORBIZ.xlsx"

# Load the Excel file
df = pd.read_excel(file_path, sheet_name="ALGO", engine="openpyxl")

# Assuming 'Index Web Link' column exists
index_web_link_col = "Index Web Link"
new_link_col = "Extracted News Link"  # Column to store extracted links

if new_link_col not in df.columns:
    df[new_link_col] = ""


# Function to extract news link from the given URL
# def extract_news_link(url):
#     try:
#         return main_func(())
#         response = requests.get(url, timeout=10)
#         response.raise_for_status()
#         soup = BeautifulSoup(
#             response.text, "html.parser"
#         )  # Find the first <ul> element with the class "font-bold"
#         news_list = soup.find("ul", class_="font-bold")

#         # Get the first <a> tag inside the <ul>
#         if news_list:
#             first_link = news_list.find("a")
#             if first_link and "href" in first_link.attrs:
#                 return first_link["href"]

#         return None
#     except requests.exceptions.RequestException as e:
#         print(f"Error fetching {url}: {e}")
#         return None
#     except Exception as e:
#         print(f"Parsing error for {url}: {e}")
#         return None


# Iterate over rows
for index, row in df.iterrows():
    web_link = row.get(index_web_link_col)

    if pd.notna(web_link):  # Ensure the web link is valid
        new_link = extract_news_link(web_link)

        if new_link and new_link not in str(row.get(new_link_col, "")):
            df.at[index, new_link_col] = (
                str(row.get(new_link_col, "")) + "; " + new_link
                if row.get(new_link_col)
                else new_link
            )

# Save the updated file
output_path = "./FORBIZ_updated.xlsx"
df.to_excel(output_path, sheet_name="ALGO", index=False, engine="openpyxl")

print(f"Updated file saved at: {output_path}")
