import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv(r"C:/Users/sm333/OneDrive/Desktop/Analysis_Project/netflix_titles.csv")
df = pd.DataFrame(data)

#no.of movies vs tv show
type_counts = df['type'].value_counts()
plt.figure(figsize = (5,5))
plt.bar(type_counts.index ,type_counts.values ,color = ['red','brown'])
plt.title('Checking Tv shows & Movies')
plt.xlabel('Type')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('Movies VS TV Show.png')
#plt.show()

#Pie chart for Rating of contents
rating_counts = df["rating"].value_counts()
plt.figure(figsize = (8,8))
plt.pie(rating_counts , labels= rating_counts.index, autopct="%1.1f%%")
plt.title("Rating of Movies & TV Shows")
plt.tight_layout()
plt.savefig('Rating Pie_chart')
plt.show()

#Histograph for movie_duration
movie_df = df[df['type'] == 'Movie'].copy()
movie_df["duration_time"]= movie_df['duration'].str.extract(r'(\d+)').astype(float)
plt.figure(figsize= (8,6))
plt.hist(movie_df["duration_time"], bins = 25 , color = 'Green', edgecolor = 'Black')
plt.title("Movie_Duration")
plt.xlabel('Duration_of_time_in min')
plt.ylabel("Number of movies")
plt.tight_layout()
plt.savefig("Duration of movies.png")
plt.show()

#Scatter plot for releasing of the content 
release_counts = df["release_year"].value_counts().sort_index()
plt.figure(figsize=(8,6))
plt.scatter(release_counts.index , release_counts.values , color = 'purple', marker='D',linewidths= 3  )
plt.title("Release year of Movies & TV Show")
plt.grid(True)
plt.xlabel("Number of year")
plt.ylabel("Release_Count")
plt.tight_layout()
plt.savefig("Release_Count")
plt.show()

#Top 10 country to release show or movies
country_counts = df["country"].value_counts().head(10)
plt.barh(country_counts.values , country_counts.index , color = 'grey')
plt.title("Top 10 Country for releasing the content")
plt.xlabel("Number of shows")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig("Top 10 Countries to release the show!!.png")
plt.show()


# Comparison between Movies and TV Shows release per year

content_yearly = df.groupby(["release_year","type"]).size().unstack().fillna(0)

fig, ax= plt.subplots(1,2 , figsize=(12,6))
#first plot:Movies
ax[0].plot(content_yearly.index , content_yearly['Movie'], color = 'grey')
ax[0].set_title("Movies released per year")
ax[0].set_xlabel("Year")
ax[0].set_ylabel("Number of movies")

#second plot: TV Show
ax[1].plot(content_yearly.index , content_yearly['TV Show'], color = 'green')
ax[1].set_title("TV Show released per year")
ax[1].set_xlabel("Year")
ax[1].set_ylabel("Number of TV show")

fig.suptitle("Comparison between Movies and TV Shows over years")
plt.tight_layout()
plt.savefig("Comparison_TV_Movies.png")
plt.show()   

#Thank You!!
