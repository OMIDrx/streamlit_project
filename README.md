# Movie API & Database Manager

A Python application that combines **Streamlit**, **SQLite**, and a public **Movie API** to search, manage, and store movie information. The project allows users to fetch movie details from an online API and perform full CRUD operations on a local database.

## Features

- Search movies by ID
- Search movies by title
- Fetch movie information from an online API
- Save API results into SQLite
- Add movies manually
- View all stored movies
- Update movie information
- Delete a movie
- Delete all movies
- Simple and interactive Streamlit interface

## Technologies

- Python
- Streamlit
- SQLite3
- Requests
- REST API

## Project Structure

```
movie-api-database/
├── app.py
├── app_api.py
├── app_db.py
├── MoviesInfo.db
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/movie-api-database.git
```

Navigate to the project folder:

```bash
cd movie-api-database
```

Install the required packages:

```bash
pip install streamlit requests
```

Run the application:

```bash
streamlit run app.py
```

## Features Overview

### Movie Search

- Search movie information using Movie ID
- Search movies by title
- Retrieve movie details from an external REST API

### Database Management

- Insert new movie records
- Store API results locally
- View all saved movies
- Update existing records
- Delete individual movies
- Remove all records from the database

## Technologies Used

- Streamlit for the user interface
- SQLite for local data storage
- Requests for API communication
- Python standard libraries

## Preview

Add screenshots of:

- Main Streamlit interface
- Movie search by ID
- Movie search by title
- Database records
- Update/Delete operations

## Future Improvements

- Movie poster support
- Genre filtering
- Pagination
- Search history
- Export database to CSV or Excel
- User authentication
- Favorites list
- Movie recommendations

## Contributing

Contributions, suggestions, and improvements are welcome. Feel free to open an issue or submit a pull request.

---

If you found this project useful, consider giving it a ⭐ on GitHub.
