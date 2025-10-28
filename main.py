import pandas as pd
import numpy as np
import matplotlib.pyplot as mp
import plotly
import plotly.express as px
import plotly.graph_objects as go

data=pd.read_csv("/Users/Tanishq/Desktop/Datascience/lesson9/covid_data.csv")

data=data[["Province_State","Country_Region","Last_Update","Lat","Long_","Confirmed","Recovered","Deaths","Active"]]
data.columns=("State","Country","Last update","Lat","Long","Confirmed","Recovered","Deaths","Active")

data["State"].fillna(value="",inplace=True) #Replaces null values to "" or nothing...
#this is where u start @1
top10_confirmed=pd.DataFrame(data.groupby("Country")["Confirmed"].sum().nlargest(10).sort_values(ascending=False)) #grouping the state count all up to make a country count and we'll take the top10 rows and put them in a descending order
print(top10_confirmed)
print(top10_confirmed.index)
fig1=px.scatter(top10_confirmed,x=top10_confirmed.index,y="Confirmed",size="Confirmed",size_max=120,color=top10_confirmed.index,title="Top 10 Countries by Confirmed Cases") #basically size and title and other stuff
fig1.write_html("Fig1.html",auto_open=True) #reads it as a HTML format and opens in ur browser..
#here is where it ends

#@2
top10_recovered=pd.DataFrame(data.groupby("Country")["Recovered"].sum().nlargest(10).sort_values(ascending=False))
print(top10_recovered)
print(top10_recovered.index)

fig2=px.scatter(top10_recovered,x=top10_recovered.index,y="Recovered",size="Recovered",size_max=120,color=top10_recovered.index,title="Top 10 Countries by Recovered Cases")

fig2.write_html("Fig2.html",auto_open=True)

top10_deaths=pd.DataFrame(data.groupby("Country")["Deaths"].sum().nlargest(10).sort_values(ascending=False))
print(top10_deaths)
print(top10_deaths.index)

fig3=px.scatter(top10_deaths,x=top10_deaths.index,y="Deaths",size="Deaths",size_max=120,color=top10_deaths.index,title="Top 10 Countries by Deaths Cases")

fig3.write_html("Fig3.html",auto_open=True)

fig3=px.scatter(top10_deaths,x=top10_deaths.index,y="Deaths",size="Deaths",size_max=120,color=top10_deaths.index,title="Top 10 Countries by Deaths Cases")

top10_active=pd.DataFrame(data.groupby("Country")["Active"].sum().nlargest(10).sort_values(ascending=False))
print(top10_active)
print(top10_active.index)

fig4=px.scatter(top10_active,x=top10_active.index,y="Active",size="Active",size_max=120,color=top10_active.index,title="Top 10 Countries by Active Cases")

fig4.write_html("Fig4.html",auto_open=True)

fig4=px.scatter(top10_active,x=top10_active.index,y="Active",size="Active",size_max=120,color=top10_active.index,title="Top 10 Countries by Active Cases")
