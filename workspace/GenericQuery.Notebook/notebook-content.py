# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {}
# META }

# CELL ********************

# Welcome to your new notebook
# Type here in the cell editor to add code!
import requests
import pandas as pd

url = "https://suelymindustria119023.protheus.cloudtotvs.com.br:4050/rest/api/oauth2/v1/token"
headers = {
    "grant_type": "password",
    "username": "power.bi",
    "password": "bi@123"
}

response = requests.get(url, headers=headers, timeout=60)
response.raise_for_status()

data = response.json()

# df = pd.json_normalize(data)
# display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
