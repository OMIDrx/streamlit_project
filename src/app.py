import streamlit as st
import app_api
import app_db

st.title('API AND DATABASE Project')

option = st.sidebar.selectbox('Enter Your Option', (
    'MOVIE API CALL BY ID',
    'MOVIE API CALL BY NAME',
    'INSERT BY USER',
    'SHOW ALL MOVIES',
    'UPDATE MOVIE',
    'DELETE MOVIE',
    'SAVE API TO DB',
    'DELETE ALL MOVIES'
))

# ---------------- API BY ID ----------------
if option == 'MOVIE API CALL BY ID':
    movie_id = st.number_input('Enter movie id', min_value=1)

    if st.button('Show Info'):
        result = app_api.get_movieinfo(movie_id)

        if result == 'ERROR':
            st.error('Wrong Movie ID')
        else:
            st.write(result)

# ---------------- API BY NAME ----------------
elif option == 'MOVIE API CALL BY NAME':
    movie_name = st.text_input('Enter movie name')

    if st.button('Search'):
        result = app_api.get_movieinfo_byname(movie_name)

        if result == 'ERROR':
            st.error('Movie not found')
        else:
            st.write(result)

# ---------------- INSERT ----------------
elif option == 'INSERT BY USER':
    title = st.text_input('Title')
    year = st.text_input('Year')
    country = st.text_input('Country')
    imdb_rate = st.number_input('IMDB Rate', min_value=1.0)

    if st.button('Add to DB'):
        app_db.insert_record(title, year, country, imdb_rate)
        st.success('Added successfully')

# ---------------- SHOW ALL ----------------
elif option == 'SHOW ALL MOVIES':
    data = app_db.get_all_movies()

    if data:
        for x in data:
            st.write(x)
    else:
        st.warning('No data found')

# ---------------- UPDATE ----------------
elif option == 'UPDATE MOVIE':
    movie_id = st.number_input('Movie ID', min_value=1)

    title = st.text_input(' Title')
    year = st.text_input(' Year')
    country = st.text_input(' Country')
    imdb_rate = st.number_input(' IMDB Rate', min_value=1.0)

    if st.button('Update'):
        app_db.update_movie(movie_id, title, year, country, imdb_rate)
        st.success('Updated successfully')

# ---------------- DELETE ----------------
elif option == 'DELETE MOVIE':
    movie_id = st.number_input('Movie ID to delete', min_value=1)

    if st.button('Delete'):
        app_db.delete_movie(movie_id)
        st.success('Deleted successfully')

# ---------------- SAVE API TO DB ----------------
elif option == 'SAVE API TO DB':
    movie_id = st.number_input('Enter movie ID', min_value=1)

    if st.button('Fetch & Save'):
        result = app_api.get_movieinfo(movie_id)

        if result == 'ERROR':
            st.error('Movie not found')
        else:
            title, year, country, imdb_rate = result
            app_db.insert_record(title, year, country, imdb_rate)
            st.success('Saved to DB')
#---------------DELET ALL--------------------
elif option == 'DELETE ALL MOVIES':
    st.text('Are You Sure?')
    if st.button('Delete All Data'):
        app_db.delete_all_movies()
        st.success('All data deleted successfully')
        









        

        
        












