## ShowData Service

ShowData is responsible for handling GET requests and retrieving data from the database for application display.

### ShowData Service Diagram

<img width="1263" height="780" alt="ShowData Service Diagram" src="https://github.com/user-attachments/assets/0c88fae7-81be-4e18-97db-0e36d02b368f" />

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

### Next Version

<img width="1336" height="778" alt="image" src="https://github.com/user-attachments/assets/054c39ca-557d-423e-a7e5-201238be63f5" />

