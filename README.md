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

Client → Load Balancer → API Gateway → ShowData → Database

### Workflow

1. **Receive Request:** Receive data retrieval requests from the API Gateway.
2. **Query Database:** Execute SQL queries to retrieve the requested data.
3. **Process Data:** Process the retrieved data before returning the response.
4. **Return Response:** Send the processed data back to the API Gateway for delivery to the client.

### Next Version

<img width="1360" height="617" alt="image" src="https://github.com/user-attachments/assets/8567a0ed-a87c-432c-87b3-63b7663d1939" />


### ER Diagram CareerHub
<img width="823" height="669" alt="image" src="https://github.com/user-attachments/assets/ac3392b7-8e2f-4195-a4c4-85eee559e252" />

# Link Git

### CareerHub
[CareerHub](https://github.com/Lapat112/CareerHub)

### WarehouseManager
[WarehouseManager](https://github.com/Lapat112/WarehouseManager)

### Load-balancer
[Load-balancer](https://github.com/Lapat112/Load-balancer)

### API-Gateway
[API-Gateway](https://github.com/Lapat112/API-Gateway)

### Upload
[Upload](https://github.com/Lapat112/Upload)

### History
[History](https://github.com/Lapat112/History)




## Installation / Setup
### Install Dependencies

Install the required Python libraries:

```bash
install

pip install uvicorn mysql-connector-python python-dotenv fastapi "psycopg[binary,pool]"


Run Service

py RountingShowData.py
