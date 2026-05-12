# Home Automation API

This project is a Flask-based API designed for home automation, interacting with a MongoDB database. It provides endpoints to manage various aspects of home automation, including storage, silos, plants, and requests.

## Project Structure

```
home-automation-api
├── app
│   ├── __init__.py          # Initializes the Flask application and MongoDB connection
│   ├── main.py              # Entry point of the application
│   ├── routes               # Contains route definitions for different collections
│   │   ├── storage.py       # Routes for managing storage collection
│   │   ├── silos.py         # Routes for managing silos collection
│   │   ├── plants.py        # Routes for managing plants collection
│   │   └── requests.py      # Routes for managing requests collection
│   └── models               # Contains database connection and models
│       └── database.py      # Handles MongoDB connection and data models
├── Dockerfile                # Instructions to build the Docker image
├── docker-compose.yml        # Defines services for Docker Compose
├── requirements.txt          # Lists Python dependencies
└── README.md                 # Project documentation
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd home-automation-api
   ```

2. **Build and run the Docker containers:**
   ```
   docker-compose up --build
   ```

3. **Access the API:**
   The API will be available at `http://localhost:5000`.

## API Usage

- **Storage Collection:**
  - Endpoints to add, retrieve, update, and delete inventory items.

- **Silos Collection:**
  - Endpoints to manage the content, weight, and fullness of silos.

- **Plants Collection:**
  - Endpoints to track what is planted in which pot.

- **Requests Collection:**
  - Endpoints to log movements in and out of the inventory and silos.

## Future Code Improvements

- Implement authentication and authorization for API access.
- Add input validation and error handling for all endpoints.
- Create automated tests for the API endpoints.
- Consider using environment variables for configuration settings.
- Enhance documentation with examples for each API endpoint.

## License

This project is licensed under the MIT License. See the LICENSE file for details.