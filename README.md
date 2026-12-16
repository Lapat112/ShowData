## ShowData Service

ShowData is responsible for handling GET requests and retrieving data from the database for display purposes.


<img width="1263" height="780" alt="image" src="https://github.com/user-attachments/assets/0c88fae7-81be-4e18-97db-0e36d02b368f" />








### Main Responsibilities

- Handle GET requests for retrieving application data.
- Connect to the database to query and retrieve data.
- Process data retrieved from the database.
- Return data to the API Gateway for delivery to the client.

### Data Flow

`Client → Load Balancer → API Gateway → ShowData → Database`

### Workflow

1. **Receive Request:** Receive data retrieval requests from the API Gateway.
2. **Query Database:** Execute SQL queries to retrieve the requested data.
3. **Process Data:** Process the data returned from the database.
4. **Return Response:** Send the retrieved data back to the API Gateway for delivery to the client.

### Summary

ShowData handles the data retrieval process from the database and returns the results to the client through the API Gateway, ensuring a clear separation of responsibilities within the system.
