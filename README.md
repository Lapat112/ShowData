## ShowData Service

ShowData is responsible for handling GET requests and retrieving data from the database for application display.

### ShowData Service Diagram

<img width="1261" height="739" alt="image" src="https://github.com/user-attachments/assets/0d974b43-79c6-4372-abac-d7e5a577bcb2" />

### Main Responsibilities

- Handle GET requests to retrieve application data.
- Connect to the database to query and retrieve data.
- Process data retrieved from the database.
- Return the processed data to the API Gateway for delivery to the client.

### Data Flow

`Client → Load Balancer → API Gateway → ShowData → Database`

### Workflow

1. **Receive Request:** Receive data retrieval requests from the API Gateway.
2. **Query Database:** Execute SQL queries to retrieve the requested data.
3. **Process Data:** Process the retrieved data before returning the response.
4. **Return Response:** Send the processed data back to the API Gateway for delivery to the client.

## Installation / Setup

### Install Dependencies

Install the required Python libraries:

```bash
pip install uvicorn mysql-connector-python python-dotenv fastapi "psycopg[binary,pool]"
