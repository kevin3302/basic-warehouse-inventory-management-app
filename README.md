# Basic Warehouse Inventory Management App

This project is a basic warehouse inventory management app that consists of a React frontend application and a FastAPI backend server.


## Project Structure

- **frontend/**: Contains the React application code.
- **backend/**: Contains the FastAPI backend server code.
- **requirements.txt**: Lists the required Python packages.
- **README.md**: Provides an overview and instructions for the project.


## Setup Instructions

1. **Clone the repository**:
   ```bash
   git clone https://github.com/kevin3302/basic-warehouse-inventory-management-app.git
   cd basic-warehouse-inventory-management-app
   ```
2. **Install dependencies**:  
   ```commandline
    pip install -r requirements.txt
   ```
   Change to frontend directory, and install node dependencies: 
   ```commandline
   cd frontend
   npm install
   ```
3. **Run the FastAPI server**: <br/>
   In the project parent directory run the command:
   ```commandline
    uvicorn server.server:app --reload
   ```
5. **Run the React app**: <br/>
   In the frontend directory run the command:
   ```commandline
    npm start
   ```
