import requests

def get_movieinfo(movie_id):
    url = f'https://moviesapi.ir/api/v1/movies/{movie_id}'
    response = requests.get(url)

    if response.status_code != 200:
        return 'ERROR'
    
    data = response.json()
    return data['title'], data['year'], data['country'], data['imdb_rating']


def get_movieinfo_byname(movie_name):
    url = 'https://moviesapi.ir/api/v1/movies'
    
    params = {'q': movie_name}
    response = requests.get(url, params=params)

    if response.status_code != 200:
        return 'ERROR'
    
    data = response.json()['data']
    
    if not data:
        return 'ERROR'
    
    movie = data[0]
    return movie['title'], movie['year'], movie['country'], movie['imdb_rating']