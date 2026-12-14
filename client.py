import requests
import pandas as pd
import matplotlib.pyplot as plt

#fastapi url
API_URL = "http://127.0.0.1:8000/countries"

#fetch all countries data
response = requests.get(API_URL, timeout=30)
response.raise_for_status()
data=response.json()

#convert data into pandas DataFrame
df = pd.DataFrame(data)

#display country data
print("\nCOUNTRY DATA:")  
print("="*50)
print(df.to_string(index=False))

#export data to csv
df.to_csv("exported_countries.csv", index=False)
print("\nCSV file exported to 'exported_countries.csv' successfully.")

#create scatter plot for countries' population vs area
plt.scatter(df['population'], df['area'])
plt.title('countries Population vs Area')
plt.xlabel('Population')
plt.ylabel('Area')
plt.grid(True)
plt.tight_layout()

#save graph 
plt.savefig("population_vs_area.png")
plt.close()
print("scatter plot saved successfully!")
